import nbformat,sys,time;from nbclient import NotebookClient
n=nbformat.read('nbk/c.ipynb',4);t=time.time();NotebookClient(n,timeout=300,kernel_name='python3',resources={'metadata':{'path':'nbk'}}).execute();print('ok',round(time.time()-t),'s')
