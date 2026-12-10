import re,unicodedata

def norm(s):
 s=re.sub(r'[¬\-]\s*\n\s*','',s)
 s=s.replace('ſ','s').replace('æ','ae').replace('Æ','AE').replace('œ','oe').replace('Œ','OE')
 s=unicodedata.normalize('NFKD',s).replace('⁄','/')
 s=''.join(c for c in s if not unicodedata.combining(c)).casefold()
 return ''.join(c for c in s if not unicodedata.combining(c) and (c.isalnum() or c in '+−-=<>⊥△□√/'))

def mdcore(s):
 # Older imports used inline furniture rather than paired zones / HTML comments.
 s=re.sub(r'\[(?:Folio|Page|Margin):[^\]\n]*\]','',s)
 s=re.sub(r'\[(Margin|Footnote|Handwritten)\][\s\S]*?\[/\1\]','',s);s=re.sub(r'<!--[\s\S]*?-->','',s);s=re.sub(r'\[(?:Diagram|Figure|Illustration|Ornament)(?::[^\]\n]*)?\]','',s);s=re.sub(r'\[Curated heading[^\]\n]*\]','',s);s=re.sub(r'\{dropcap:([^|}]+)[^}]*\}',r'\1',s);s=re.sub(r'\{printer-error-correction:[^}]*\}','',s);s=re.sub(r'\[/?(?:Subhead|Margin|Footnote|Handwritten|Other|Calculation)(?:[^\]\n]*)\]','',s);s=re.sub(r'\[Blank page\]','',s);s=re.sub(r'^#+\s*','',s,flags=re.M);return s.replace('*','')

def match(query,text):
 # Exact semiglobal Levenshtein: candidate prefix/suffix are free; all query characters count.
 m=len(text);prev=[0]*(m+1);starts=list(range(m+1))
 for i,qi in enumerate(query,1):
  cur=[i]+[0]*m;ss=[0]*(m+1)
  for j,tj in enumerate(text,1):
   diag=prev[j-1]+(qi!=tj);delete=prev[j]+1;insert=cur[j-1]+1
   if diag<=delete and diag<=insert:cur[j]=diag;ss[j]=starts[j-1]
   elif delete<=insert:cur[j]=delete;ss[j]=starts[j]
   else:cur[j]=insert;ss[j]=ss[j-1]
  prev,starts=cur,ss
 best=min(prev);end=min((j for j in range(m+1) if prev[j]==best),key=lambda j:(abs(j-starts[j]-len(query)),j));start=starts[end]
 return dict(errors=best,cer=best/max(len(query),1),start=start,end=end,matched_normalized=text[start:end])