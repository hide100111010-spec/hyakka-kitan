// 形に、アプリの判定で名前がつくか調べ、有望なものを並べる
const W='/home/claude/shogi/web/',fs=require('fs');Object.assign(globalThis,require(W+'core.js'));const O=JSON.parse(fs.readFileSync('form.json'));
const src=fs.readFileSync(W+'senpo.js','utf8');const i=src.indexOf('const CP');const CP=eval(src.slice(src.indexOf('[',i-0),0)||'null');
