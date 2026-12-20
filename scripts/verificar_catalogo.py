#!/usr/bin/env python3
"""Valida la bóveda Filmoteca Noir; no comprueba URLs por red."""
import json,sys,unicodedata
from pathlib import Path
from urllib.parse import urlsplit
p=Path(__file__).resolve().parents[1]/'peliculas.json'
films=json.loads(p.read_text(encoding='utf-8'))
C={'asesino','atraco','familiar','corrupcion','conspiracion','mafia','venganza','desaparicion','caza','asesinato','espionaje'}
T={'thriller','investigacion','psicologico','humor','erotico','judicial','futurista'}
G={'Cine negro clásico','Policíaco','Cine de detectives','Thriller criminal','Neo-noir','Gánsteres','Cine de atracos','Cine de espías','Comedia negra','Drama judicial'}
err=[];seen=set()
for i,f in enumerate(films):
 name=f.get('title','SIN TÍTULO')
 for field in ('title','country','year','director','actors','screenplay','synopsis','poster','watch','tone','genres'):
  if not f.get(field):err.append(f'{name}: campo vacío {field}')
 if f.get('id')!=i:err.append(f'{name}: id incorrecto {f.get("id")} (posición {i})')
 key=(name.casefold(),f.get('year'))
 if key in seen:err.append(f'{name}: duplicado')
 seen.add(key)
 for field,allowed in (('crime',C),('tone',T),('genres',G)):
  values=f.get(field,[])
  if not isinstance(values,list):err.append(f'{name}: {field} no es lista');continue
  err.extend(f'{name}: {field} contiene etiqueta desconocida: {v}' for v in values if v not in allowed)
 if not 0<=len(f.get('crime',[]))<=3:err.append(f'{name}: trama con un máximo de tres etiquetas')
 if not 1<=len(f.get('tone',[]))<=3:err.append(f'{name}: enfoque con una a tres etiquetas')
 for field in ('crime','tone'):
  vals=f.get(field,[])
  if isinstance(vals,list) and len(vals)!=len(set(vals)):err.append(f'{name}: etiquetas repetidas en {field}')
 if not 1<=len(f.get('genres',[]))<=3:err.append(f'{name}: debe tener género principal y un máximo de dos secundarios')
 if len(f.get('genres',[]))!=len(set(f.get('genres',[]))):err.append(f'{name}: etiquetas de género duplicadas')
 if urlsplit(f.get('poster','')).scheme!='https':err.append(f'{name}: URL de cartel inválida')
 if urlsplit(f.get('watch','')).netloc!='www.justwatch.com':err.append(f'{name}: ¿Dónde verla? no utiliza JustWatch')
combos={(c,t) for f in films for c in f.get('crime',[]) for t in f.get('tone',[])}
print(f'{len(films)} películas, {len(combos)}/{len(C)*len(T)} combinaciones cubiertas, {sum(bool(f.get("posterAlternativo")) for f in films)} carteles con reserva')
if err:
 for e in err:print('ERROR',e,file=sys.stderr)
 sys.exit(1)
print('OK: IDs, campos, duplicados, etiquetas y enlace JustWatch (no comprueba contenido remoto)')
