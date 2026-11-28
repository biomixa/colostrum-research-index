import xml.etree.ElementTree as E, json, re, csv, sys
r=E.parse(sys.argv[1]).getroot()
NUMW={'twelve':12,'fourteen':14,'sixteen':16,'eighteen':18,'twenty':20,'thirty':30,'forty':40,'fifty':50,'sixty':60}
TOP=[('Exercise & sport',r'athlet|exercis|cyclist|runner|training|sport|endurance|military|soldier|heat stress|performance|resistance'),
 ('Gut barrier & GI',r'intestinal permeab|gut|gastro|diarrh|bowel|colitis|NSAID|necrotizing|enterocolitis|mucositis|IBS|Crohn|H\. pylori|Helicobacter|Clostridi|cryptospor|rotavirus|E\. coli|Escherichia'),
 ('Upper respiratory & immunity',r'respiratory|URTI|cold|influenza|infection|immun|COVID|SARS'),
 ('Infant & preterm nutrition',r'preterm|infant|neonat|children|child|pediatric|paediatric'),
 ('Older adults & body composition',r'older|elderly|aging|ageing|body composition|muscle'),
 ('Metabolic',r'diabet|glucose|insulin|obes|metabolic')]
rows=[]
for a in r.findall('PubmedArticle'):
    mc=a.find('MedlineCitation'); art=mc.find('Article')
    pmid=mc.findtext('PMID'); title=''.join(art.find('ArticleTitle').itertext()).strip()
    ab=' '.join(''.join(x.itertext()) for x in art.findall('Abstract/AbstractText'))
    if 'colostr' not in (title+ab).lower(): continue
    j=art.find('Journal'); journal=j.findtext('ISOAbbreviation') or j.findtext('Title')
    y=j.findtext('JournalIssue/PubDate/Year') or (j.findtext('JournalIssue/PubDate/MedlineDate') or '')[:4]
    au=art.findall('AuthorList/Author'); 
    def nm(x): return (x.findtext('LastName') or x.findtext('CollectiveName') or '')+(' '+x.findtext('Initials') if x.findtext('Initials') else '')
    authors=(nm(au[0])+(' et al.' if len(au)>1 else '')) if au else ''
    pts=[p.text for p in art.findall('PublicationTypeList/PublicationType')]
    design='Meta-analysis' if 'Meta-Analysis' in pts else 'Systematic review' if 'Systematic Review' in pts else 'Randomized controlled trial' if 'Randomized Controlled Trial' in pts else 'Review' if 'Review' in pts else 'Clinical trial' if any('Clinical Trial' in p for p in pts) else 'Other'
    if design in('Meta-analysis','Systematic review','Review'): n=''
    else:
        m=re.search(r'\b[nN]\s*=\s*(\d{2,4})\b',ab) or re.search(r'\b(\d{2,4})\s+(?:healthy |male |female |elite |trained |recreational |adult |young |older )*(?:participants|subjects|volunteers|patients|athletes|men|women|adults|children|infants|cyclists|runners|individuals)',ab)
        n=m.group(1) if m else ''
    topic=next((t for t,p in TOP if re.search(p,title,re.I)),None) or next((t for t,p in TOP if re.search(p,ab,re.I)),'Other')
    ids={i.get('IdType'):i.text for i in a.findall('PubmedData/ArticleIdList/ArticleId')}
    rows.append(dict(pmid=pmid,year=y,first_author=authors,journal=journal,title=title,design=design,n=n,topic=topic,doi=ids.get('doi',''),pmcid=ids.get('pmc',''),pubmed_url='https://pubmed.ncbi.nlm.nih.gov/%s/'%pmid))
rows.sort(key=lambda x:(-int(x['year'] or 0),x['first_author']))
json.dump(rows,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
from collections import Counter
print(len(rows),Counter(r['design'] for r in rows),Counter(r['topic'] for r in rows),sum(1 for r in rows if r['n']))
