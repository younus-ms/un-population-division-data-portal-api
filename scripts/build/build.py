import json
head=open('/tmp/unpd/build/head.html').read()
js=''.join(open('/tmp/unpd/build/app%d.js'%i).read() for i in (1,2,3,4))
data=open('/tmp/unpd/payload.json').read()
an=open('/tmp/unpd/analyses_partial.json').read()
out=head+'\nconst DATA = '+data+';\nconst ANALYSES = '+an+';\n'+js+'\n</script>\n</body>\n</html>\n'
open('/tmp/unpd/build/index.html','w',encoding='utf-8').write(out)
print('index.html MB', round(len(out.encode())/1e6,2))
