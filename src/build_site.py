import re
s=open('index_artifact.html',encoding='utf-8').read()
head='''<meta name="theme-color" content="#0e261b">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="콕이랑">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
'''
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n'+head,1)
i=s.rindex('</script>')
s=s[:i]+"\nif('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});\n"+s[i:]
open('index.html','w',encoding='utf-8').write(s)
