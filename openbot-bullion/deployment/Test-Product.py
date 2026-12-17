"""Smoke-test a single release archive on its target OS without live accounts."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path


def run(*args, **kwargs):
    return subprocess.run([str(a) for a in args], check=True, **kwargs)


def docker():
    return ["wsl", "-d", "Ubuntu", "--exec", "docker"] if os.name == "nt" else ["docker"]


def test(archive, edition, node_cli, source, go):
    computed = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert computed == Path(str(archive) + ".sha256").read_text().split()[0]
    with tempfile.TemporaryDirectory(prefix="bbms-product-test-") as tmp:
        folder = Path(tmp)
        if os.name == "nt":
            with zipfile.ZipFile(archive) as z:
                z.extractall(folder)
        else:
            with tarfile.open(archive) as tar:
                tar.extractall(folder, filter="data")
        repo = folder / edition
        for entry in (repo / "SHA256SUMS.txt").read_text().splitlines():
            expect, name = entry.split("  ",1)
            assert hashlib.sha256((repo / name).read_bytes()).hexdigest() == expect, name
        platform = (repo / "platform.txt").read_text().strip()
        adapter = repo/"bin"/("bullion-whatsapp.exe" if os.name=="nt" else "bullion-whatsapp")
        receipt = run(adapter,"-state-dir",folder/"fixture","-fixture",capture_output=True,text=True).stdout
        assert "demo_booked" in receipt, receipt
        if source:
            router = adapter.with_name("bullion-router" + adapter.suffix)
            run(go,"test","-count=1","./...",cwd=source/"transport",env={**os.environ,"BULLION_ROUTER":str(router)})
        scope = folder / "instance"
        options = []
        if platform == "OpenBot":
            options += ["--platform-cli",node_cli]
        if platform == "Rakazo":
            f = folder/"fake-login.json"
            f.write_text('{"email":"fixture@example.invalid","password":"unused test value"}')
            f.chmod(0o600)
            options += ["--rakazo-login",f]
        installer = repo/"install.py"
        try:
            run(sys.executable,installer,"install","--root",scope,"--codex",sys.executable,
                "--booking-agent","synthetic-fixture","--sheet-url","https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit",*options)
            run(sys.executable,installer,"install","--root",scope)
            cfg = json.loads((scope/"server.json").read_text())
            result = run(*docker(),"exec",cfg["pgContainer"],"psql","-XAt","-U","postgres","-d","bullion_trial","-c",
                         "SELECT edition || ':' || installation FROM public.toolaah_installation; SELECT count(*) FROM booking_results;",capture_output=True,text=True)
            assert result.stdout.splitlines()==[f"{platform}:{cfg['installationId']}","0"], result.stdout
            assert not (scope/"whatsapp/dedicated-device.db").exists()
        finally:
            config = scope/"server.json"
            if config.is_file():
                settings = json.loads(config.read_text())
                name = settings["pgContainer"]
                identity = settings["installationId"]
                label = '{{index .Config.Labels "org.toolaah.bbms.installation"}}'
                db = subprocess.run([*docker(),"inspect","--type","container",name,"--format",label],capture_output=True,text=True)
                if db.returncode == 0 and db.stdout.strip() == identity:
                    run(*docker(),"rm","--force",name,stdout=subprocess.DEVNULL)
                volume = name+"-data"
                label = '{{index .Labels "org.toolaah.bbms.installation"}}'
                disk = subprocess.run([*docker(),"volume","inspect",volume,"--format",label],capture_output=True,text=True)
                if disk.returncode == 0 and disk.stdout.strip() == identity:
                    run(*docker(),"volume","rm",volume,stdout=subprocess.DEVNULL)
        print(f"{edition}: archive checksums, offline booking, database isolation and reinstall passed.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", type=Path)
    cli.add_argument("edition")
    cli.add_argument("--openbot-cli",type=Path)
    cli.add_argument("--source",type=Path,help="Run the Go transport tests with the packaged router")
    cli.add_argument("--go",default="go")
    args = cli.parse_args()
    test(args.archive, args.edition, args.openbot_cli, args.source, args.go)
