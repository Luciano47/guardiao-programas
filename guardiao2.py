import hashlib,os,json
def hash_arquivo(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def registrar(pastas):
    return {p:hash_arquivo(os.path.join(r,f)) for pasta in pastas for r,_,fs in os.walk(pasta) for f in fs if f.endswith(('.py','.php','.js','.java','.cpp')) for p in [os.path.join(r,f)]}
def verificar(base,atual): return [p for p,h in base.items() if atual.get(p)!=h]
if __name__=="__main__": print("Guardião ativo")
# Obscuro: sem interface, registro codificado, alerta silencioso
import base64
def registro_obscuro(d): return base64.b64encode(str(d).encode()).decode()
def reagir(anomalia): return "BLOQUEIO IMEDIATO" if anomalia else "VIGIA"
