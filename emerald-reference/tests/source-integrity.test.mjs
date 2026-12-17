import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,readdirSync} from 'node:fs';
import {join} from 'node:path';
test('UI source and HTML remain valid UTF-8 so financial symbols and labels render correctly',()=>{
 const files=['index.html',...readdirSync('src').filter(f=>/\.(jsx|js|css)$/.test(f)).map(f=>join('src',f))];
 for(const file of files)assert.doesNotThrow(()=>new TextDecoder('utf-8',{fatal:true}).decode(readFileSync(file)),file);
});
test('Normal product shell has no rejected review toolbar or developer breadcrumb',()=>{
 const app=readFileSync('src/App.jsx','utf8');
 assert.ok(!app.includes('className="review-bar"'));
 assert.ok(!app.includes('className="eyebrow"'));
 assert.ok(!app.includes('className="product-footer"'));
});
