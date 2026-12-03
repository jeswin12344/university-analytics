from pathlib import Path
import csv, random, sqlite3, datetime, json
P=Path(__file__).resolve().parent
random.seed(42)
for d in ['data','outputs']: (P/d).mkdir(exist_ok=True)
def write(name, cols, rows):
 with (P/'data'/name).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(cols);w.writerows(rows)
services=[(1,'IT support'),(2,'Library'),(3,'Student advising'),(4,'Facilities')]
write('services.csv',['service_id','service_name'],services)
rows=[]
for i in range(1,1201):
 day=datetime.date(2025,1,1)+datetime.timedelta(days=random.randrange(365)); service=random.randint(1,4); hours=round(random.uniform(.5,60),1); status=random.choices(['Closed','Open'],[.85,.15])[0]
 rows.append((i,service,str(day),status,hours if status=='Closed' else '',random.randint(1,5) if status=='Closed' else ''))
rows += [rows[0],(1201,99,'2025-12-01','Closed',10,4),(1202,1,'2025-12-02','Closed',-2,3),(1203,2,'2025-12-03','Closed','','')]
write('requests_raw.csv',['request_id','service_id','request_date','status','resolution_hours','satisfaction'],rows)
con=sqlite3.connect(':memory:');con.executescript((P/'sql/schema.sql').read_text())
con.executemany('INSERT INTO services VALUES (?,?)',services)
con.executemany('INSERT INTO raw_requests VALUES (?,?,?,?,?,?)',[(a,b,c,d,e if e!='' else None,f if f!='' else None) for a,b,c,d,e,f in rows]);con.executescript((P/'sql/quality.sql').read_text());con.executescript((P/'sql/transform.sql').read_text())
for name,query in [('service_kpis','SELECT * FROM service_kpis'),('monthly_kpis','SELECT * FROM monthly_kpis'),('quality_issues','SELECT * FROM quality_issues'),('requests_clean','SELECT * FROM requests')]:
 cur=con.execute(query)
 with (P/'outputs'/f'{name}.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow([x[0] for x in cur.description]);w.writerows(cur.fetchall())
assert con.execute('SELECT count(*) FROM requests').fetchone()[0]==1200
assert con.execute('SELECT count(*) FROM quality_issues').fetchone()[0]==5
print('Validation passed: 1200 clean records; 5 quality flags (including both duplicate occurrences).')
services_data=[dict(zip(['service','requests','closed','avg_hours','avg_satisfaction'],r)) for r in con.execute('SELECT * FROM service_kpis')]
monthly=[dict(zip(['month','requests','closed'],r)) for r in con.execute('SELECT * FROM monthly_kpis')]
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>University service analytics</title><style>body{font:16px system-ui;max-width:950px;margin:40px auto;padding:0 20px;color:#183047;background:#f5f8fb}section{background:white;padding:22px;border-radius:12px;margin:20px 0}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:10px;border-bottom:1px solid #ddd} .bar{background:#257b91;height:18px;border-radius:3px;display:inline-block;vertical-align:middle}small{color:#526577}</style><h1>University service operations</h1><p>Independent portfolio demonstration · synthetic data · 2025</p><section><h2>Service performance</h2><label>Service <select id="filter"><option>All</option></select></label><table><thead><tr><th>Service</th><th>Requests</th><th>Closed</th><th>Avg resolution (h)</th><th>Avg satisfaction / 5</th></tr></thead><tbody id="body"></tbody></table></section><section><h2>Monthly demand</h2><small>All services</small><div id="months"></div></section><section><h2>Data quality</h2><p>1,204 raw rows → 1,200 clean requests. Four surplus or invalid rows removed; five quality flags include both occurrences of one duplicated ID.</p></section><script>const data=DATA;const monthly=MONTHLY;const filter=document.getElementById('filter');data.forEach(x=>filter.add(new Option(x.service)));function render(){document.getElementById('body').innerHTML=data.filter(x=>filter.value==='All'||x.service===filter.value).map(x=>`<tr><td>${x.service}</td><td>${x.requests}</td><td>${x.closed}</td><td>${x.avg_hours}</td><td>${x.avg_satisfaction}</td></tr>`).join('')}filter.onchange=render;render();document.getElementById('months').innerHTML=monthly.map(x=>`<p>${x.month} &nbsp; <span class="bar" style="width:${x.requests/Math.max(...monthly.map(y=>y.requests))*65}%"></span> ${x.requests}</p>`).join('');</script></html>'''.replace('DATA',json.dumps(services_data)).replace('MONTHLY',json.dumps(monthly))
(P/'index.html').write_text(html)
