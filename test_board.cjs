const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
function make(value='') {
  return {value, textContent:'', dataset:{}, listeners:{},
    setAttribute(){}, addEventListener(name,cb){this.listeners[name]=cb}};
}
const nodes = new Map([['h',make('1')], ['answer',make()]]);
const buttons = ['-0.1','0','0.1','1'].map(h=>Object.assign(make(),{dataset:{h}}));
const document = {getElementById(id){if(!nodes.has(id))nodes.set(id,make());return nodes.get(id)}, querySelectorAll(){return buttons}};
vm.runInNewContext(fs.readFileSync('index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1],{document,window:{}});
assert.match(nodes.get('slopeText').textContent,/= 3\./);
buttons[0].listeners.click(); assert.match(nodes.get('slopeText').textContent,/= 1\.9\./);
buttons[1].listeners.click(); assert.match(nodes.get('slopeText').textContent,/undefined/);
buttons[2].listeners.click(); assert.match(nodes.get('slopeText').textContent,/= 2\.1\./);
nodes.get('answer').value='5/2'; nodes.get('quiz').listeners.submit({preventDefault(){}}); assert.match(nodes.get('feedback').textContent,/^Correct/);
nodes.get('answer').value='2'; nodes.get('quiz').listeners.submit({preventDefault(){}}); assert.match(nodes.get('feedback').textContent,/Try again/);
nodes.get('read').listeners.click(); assert.match(nodes.get('speechStatus').textContent,/not available/);
console.log('7 board assertions passed');
