const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const html = fs.readFileSync(path.join(__dirname,"../docs/index.html"),"utf8");
const read = id => JSON.parse(html.match(new RegExp('<script id="'+id+'" type="application/json">([\\s\\S]*?)</script>'))[1]);
class Element {
  constructor(){this.children=[];this.value="";this.textContent="";this.style={};this.listeners={};this.hidden=false;}
  append(...items){this.children.push(...items);}
  replaceChildren(){this.children=[];}
  addEventListener(event,fn){this.listeners[event]=fn;}
  click(){this.listeners.click?.();}
}
const elements=new Map();
function get(id){if(!elements.has(id))elements.set(id,new Element());return elements.get(id);}
get("fixtures").textContent=JSON.stringify(read("fixtures"));
get("report").textContent=JSON.stringify(read("report"));
get("threshold").value="0.8";
let file;
const document={getElementById:get,createElement:()=>new Element()};
const sandbox={document,Intl,console,Blob,URL:{createObjectURL:(value)=>{file=value;return "blob:test"},revokeObjectURL:()=>{}},setTimeout:()=>{}};
vm.createContext(sandbox);
vm.runInContext(html.match(/<script>\s*([\s\S]*?)<\/script>/)[1],sandbox);
for(const row of read("fixtures")){
  get("preset").value=row.id;get("preset").listeners.change();
  assert.equal(get("decision").textContent.includes("revisão"),row.expected==="REVIEW");
}
get("preset").value="D02";get("preset").listeners.change();
assert.equal(get("reasons").children[0].textContent,"Classe de pressão não informada");
get("pressure_class").value="150";get("pressure_class").listeners.input();
assert.match(get("decision").textContent,/Pronto/);
get("reset").click();assert.match(get("decision").textContent,/revisão/);
get("export").click();assert.ok(file instanceof Blob);
file.text().then(payload=>{
  const evidence=JSON.parse(payload);assert.equal(evidence.triage,"REVIEW");assert.deepEqual(evidence.evidence,["missing:pressure_class"]);
  assert.equal(get("f1").textContent,"95,48%");
  get("threshold").value="0.9";get("threshold").listeners.change();assert.equal(get("review").textContent,"1.117");
  console.log("PASS: 8 fixture decisions, edited attributes, reset, evidence JSON, metric and threshold");
}).catch(error=>{console.error(error);process.exitCode=1});
