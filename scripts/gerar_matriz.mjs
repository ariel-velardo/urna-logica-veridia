import fs from 'node:fs/promises';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const root = new URL('../', import.meta.url);
const dados = JSON.parse(await fs.readFile(new URL('dist/documentacao/matriz_dados.json', root), 'utf8'));
const wb = Workbook.create();
function letra(n) { let s=''; for (;n>0;n=Math.floor((n-1)/26)) s=String.fromCharCode(65+(n-1)%26)+s; return s; }
await fs.mkdir(new URL('docs/entrega/', root), {recursive:true});
for (const [name, d] of Object.entries(dados)) {
  const sh = wb.worksheets.add(name);
  const last=letra(d.headers.length+1), end=d.rows.length+6;
  sh.showGridLines=false;
  sh.getRange(`B2:${last}${end}`).format.font={name:'Helvetica Neue',size:10,color:'#233B50'};
  sh.getRange(`B2:${last}${end}`).format.verticalAlignment='center';
  sh.getRange('A:A').format.columnWidth=2.83203125;
  sh.getRange('B2').values=[[d.title]];
  sh.getRange(`B2:${last}2`).format.font={size:14,bold:true};
  sh.getRange(`B2:${last}2`).format.borders={bottom:{style:'thin',color:'#AABFCC'}};
  sh.getRange('B3').values=[[name]];
  sh.getRange(`B6:${last}6`).values=[d.headers];
  sh.getRange(`B7:${last}${end}`).values=d.rows;
  sh.getRange(`B6:${last}${end}`).format.wrapText=true;
  sh.getRange(`B6:${last}6`).format.fill='#F2F2F2';
  sh.getRange(`B6:${last}6`).format.font={bold:true};
  sh.getRange(`B6:${last}6`).format.horizontalAlignment='center';
  sh.getRange(`B6:${last}${end}`).format.columnWidth=30;
  sh.getRange('B:B').format.columnWidth=name==='Visão geral'?29:16;
  if(name==='Visão geral') sh.getRange('C:C').format.columnWidth=100;
  if(name==='Rastreabilidade') {
    sh.getRange('C:C').format.columnWidth=20;
    sh.getRange('D:F').format.columnWidth=27;
    sh.getRange('G:J').format.columnWidth=35;
    sh.getRange('K:K').format.columnWidth=42;
    sh.getRange('L:N').format.columnWidth=30;
    sh.getRange('O:O').format.columnWidth=32;
    sh.getRange('P:W').format.columnWidth=42;
  }
  if(name==='Testes') sh.getRange('E:E').format.columnWidth=95;
  if(name==='Testes') {
    sh.getRange('B:B').format.columnWidth=37;
    sh.getRange('C:C').format.columnWidth=52;
    sh.getRange('D:D').format.columnWidth=20;
  }
  if(name==='Requisitos') sh.getRange('B:G').format.columnWidth=55;
  if(name==='Referências acadêmicas') sh.getRange('C:F').format.columnWidth=50;
  sh.getRange(`B6:${last}${end}`).format.autofitRows();
  sh.getRange('B6:'+last+'6').format.rowHeight=40;
  sh.freezePanes.freezeRows(6);
  sh.freezePanes.freezeColumns(name==='Rastreabilidade'?4:2);
  const table=sh.tables.add(`B6:${last}${end}`,true,`DocTable${wb.worksheets.items.length}`);
  table.style='TableStyleLight9';
  table.showFilterButton=true;
  if(name==='Rubrica') sh.getRange('D14').formulas=[['=SUM(D7:D13)']];
}
wb.worksheets.getItem('Visão geral').getRange('C15').formulas=[['=Rubrica!D14']];
const pesos=wb.worksheets.getItem('Rubrica');
pesos.getRange('D7:D13').format.fill='#FFF3CC';
pesos.getRange('D7').values=[[25]];
wb.recalculate();
if(wb.worksheets.getItem('Visão geral').getRange('C15').values[0][0]!==125) throw new Error('Soma não propagou peso editado.');
pesos.getRange('D7').values=[[20]];
wb.recalculate();
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!',options:{useRegex:true,maxResults:20},maxChars:1200})).ndjson);
for (const name of Object.keys(dados)) {
  const preview=await wb.render({sheetName:name,range:name==='Visão geral'?'B2:C18':'B2:F11',scale:1.2,format:'png'});
  await fs.writeFile(new URL(`dist/documentacao/preview-${Object.keys(dados).indexOf(name)}.png`,root),new Uint8Array(await preview.arrayBuffer()));
}
const output=await SpreadsheetFile.exportXlsx(wb);
await output.save(new URL('docs/entrega/MATRIZ_INSPECAO_CODIGO.xlsx',root).pathname.replace(/^\/(\w:)/,'$1'));
console.log('XLSX exportado: seis abas.');
