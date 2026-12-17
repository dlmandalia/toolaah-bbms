"""Build Linux and cross-compile Windows archives from staged editions in Linux."""
import argparse
import hashlib
import os
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
from pathlib import Path


NAMES = ["bullion-demo", "bullion-native", "bullion-sinks", "bullion-router", "bullion-documents", "bullion-allocation", "bullion-measure"]


def run(args, cwd, env=None):
    subprocess.run([str(a) for a in args], cwd=cwd, env=env, check=True)


def pack(repo, out, system, rust_target, go):
    windows = system == "windows"
    env = dict(os.environ, CARGO_TARGET_DIR=str(rust_target), CGO_ENABLED="1")
    rust_args = ["cargo", "build", "--locked", "--release", "--bins"]
    target = rust_target / "release"
    suffix = ".exe" if windows else ""
    if windows:
        triple = "x86_64-pc-windows-gnu"
        rust_args += ["--target", triple]
        target = rust_target / triple / "release"
        env.update(CARGO_TARGET_X86_64_PC_WINDOWS_GNU_LINKER="x86_64-w64-mingw32-gcc",
                   CC="x86_64-w64-mingw32-gcc", GOOS="windows", GOARCH="amd64")
    run(rust_args, repo / "engine", env)
    with tempfile.TemporaryDirectory(prefix="bbms-archive-") as tmp:
        root = Path(tmp) / repo.name
        root.mkdir()
        for file in ("README.md", "AGENTS.md", "Booking.md", "Guha.md", "Modifier.md",
                     "INSTALL-WITH-AI.md", "SPECIALIST-TRIAL.md", "install.py", "setup_platform.py",
                     "provision-specialists.py", "File-Processing.md", "Nala.md",
                     "platform.txt", "schema.sql"):
            if (repo / file).is_file():
                shutil.copy2(repo / file, root / file)
        if (repo / "modifier").is_dir():
            shutil.copytree(repo / "modifier", root / "modifier",
                            ignore=shutil.ignore_patterns("router.rs", "__pycache__"))
        if (repo / "fixtures").is_dir():
            shutil.copytree(repo / "fixtures", root / "fixtures")
        binaries = root / "bin"
        binaries.mkdir()
        for name in NAMES:
            shutil.copy2(target / (name + suffix), binaries)
        run([go, "build", "-trimpath", "-ldflags=-s -w", "-o", binaries / ("bullion-whatsapp" + suffix), "."], repo / "transport", env)
        archive = out / (f"{repo.name}-{system}-x64" + (".zip" if windows else ".tar.gz"))
        save_archive(root, archive)


def save_archive(root, archive):
    with (root / "SHA256SUMS.txt").open("w", encoding="ascii") as checksums:
        for path in sorted(root.rglob("*")):
            if path.is_file() and path.name != "SHA256SUMS.txt":
                checksums.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(root).as_posix()}\n")
    temporary = archive.with_name(archive.name + ".tmp")
    if archive.suffix == ".zip":
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=5) as z:
            for file in root.rglob("*"):
                if file.is_file():
                    z.write(file, file.relative_to(root.parent))
    else:
        with tarfile.open(temporary, "w:gz", compresslevel=5) as tar:
            tar.add(root, arcname=root.name)
    temporary.replace(archive)
    Path(str(archive) + ".sha256").write_text(f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n", encoding="ascii")
    print(archive, flush=True)


def refresh(repo, out, system, rust_target):
    windows = system == "windows"
    archive = out / (f"{repo.name}-{system}-x64" + (".zip" if windows else ".tar.gz"))
    target = rust_target / "x86_64-pc-windows-gnu/release" if windows else rust_target / "release"
    measure = "bullion-measure.exe" if windows else "bullion-measure"
    if b'"USHA",2,-3127' in (target/measure).read_bytes():
        raise RuntimeError("Rebuild telemetry from staged source before updating this archive.")
    with tempfile.TemporaryDirectory(prefix="bbms-refresh-") as tmp:
        if windows:
            with zipfile.ZipFile(archive) as z:
                z.extractall(tmp)
        else:
            with tarfile.open(archive) as tar:
                tar.extractall(tmp, filter="data")
        root = Path(tmp) / repo.name
        for name in ("install.py", "README.md", "AGENTS.md"):
            shutil.copy2(repo/name, root/name)
        shutil.copy2(target/measure, root/"bin"/measure)
        save_archive(root, archive)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("stage", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("system", choices=["linux", "windows"])
    cli.add_argument("--target", required=True, type=Path)
    cli.add_argument("--go", default="go")
    cli.add_argument("--only", choices=["Toolah-Okra", "Toolah-OpenBot", "Toolah-Rakazo"])
    cli.add_argument("--refresh", action="store_true", help="Refresh installer and telemetry in already built packages")
    args = cli.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name in ([args.only] if args.only else ["Toolah-Okra", "Toolah-OpenBot", "Toolah-Rakazo"]):
        if args.refresh:
            refresh(args.stage / name, args.output, args.system, args.target)
        else:
            pack(args.stage / name, args.output, args.system, args.target, args.go)
