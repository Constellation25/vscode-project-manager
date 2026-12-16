from fastapi import FastAPI
app=FastAPI(title='vscode-project-manager')
@app.get('/api/health')
def h(): return {'status':'ok','node':'vscode-project-manager'}
