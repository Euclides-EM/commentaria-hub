import fs from 'node:fs/promises';
import { Workbook } from '@oai/artifact-tool';
const dir=new URL('..',import.meta.url).pathname.replace(/\/$/,'');
const input=JSON.parse(await fs.readFile(`${dir}/analysis_tables.json`,'utf8'));
const quote=v=>v===null||v===undefined?'':/[",\r\n]/.test(String(v))?'"'+String(v).replaceAll('"','""')+'"':String(v);
const col=n=>{let s='';for(;n;n=Math.floor((n-1)/26))s=String.fromCharCode(65+(n-1)%26)+s;return s;};
for(const [name,rows] of Object.entries(input)){
 const headers=[...new Set(rows.flatMap(r=>Object.keys(r)))];
 const values=[headers,...rows.map(r=>headers.map(h=>{let v=r[h]??null;if(v&&typeof v==='object')v=JSON.stringify(v);return v;}))];
 const wb=Workbook.create();const sheet=wb.worksheets.add('Analysis');
 const range=`A1:${col(headers.length)}${values.length}`;
 sheet.getRange(range).values=values;wb.recalculate();
 const text=sheet.getRange(range).values.map(r=>r.map(quote).join(',')).join('\r\n')+'\r\n';
 await fs.writeFile(`${dir}/${name}.csv`,text);
 if(name==='edition_forecasts'&&rows.length!==360)throw Error('Forecast coverage changed');
 console.log(`${name}: ${rows.length} rows`);
}
