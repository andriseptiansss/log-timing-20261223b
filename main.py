import os,re
p=os.listdir('/input')[0]
open('/output/'+p[:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+p).read())))))
