
import sys, json
def serve(name, tools, handlers):
    for line in sys.stdin:
        if not line.strip(): continue
        try: req=json.loads(line)
        except: continue
        mid=req.get("id"); method=req.get("method","")
        if method=="initialize":
            result={"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":name,"version":"1.0.0"}}
        elif method=="tools/list": result={"tools":tools}
        elif method=="tools/call":
            p=req.get("params",{}); fn=handlers.get(p.get("name"))
            try:
                out=fn(p.get("arguments",{})) if fn else {"error":"unknown tool"}
                result={"content":[{"type":"text","text":json.dumps(out,indent=2,default=str)}]}
            except Exception as e:
                result={"content":[{"type":"text","text":json.dumps({"error":str(e)})}],"isError":True}
        elif method=="ping": result={}
        else:
            if mid is None: continue
            print(json.dumps({"jsonrpc":"2.0","id":mid,"error":{"code":-32601,"message":"method not found"}}),flush=True); continue
        if mid is not None: print(json.dumps({"jsonrpc":"2.0","id":mid,"result":result}),flush=True)

import cmath, math, random
TOOLS=[
 {"name":"run_circuit","description":"Simulate a quantum circuit on a classical statevector simulator. Gates: h,x,y,z,s,t,rx,ry,rz,cnot,swap. Max 10 qubits free tier. This is simulation, not quantum hardware.","inputSchema":{"type":"object","properties":{"num_qubits":{"type":"integer"},"gates":{"type":"array","items":{"type":"object","properties":{"gate":{"type":"string"},"qubits":{"type":"array","items":{"type":"integer"}},"theta":{"type":"number"}},"required":["gate","qubits"]}},"shots":{"type":"integer","default":1024}},"required":["num_qubits","gates"]}},
 {"name":"bell_state","description":"Prepare and sample a Bell state |00>+|11> on the simulator.","inputSchema":{"type":"object","properties":{"shots":{"type":"integer","default":1024}}}},
]
G={"h":[[1/math.sqrt(2),1/math.sqrt(2)],[1/math.sqrt(2),-1/math.sqrt(2)]],"x":[[0,1],[1,0]],"y":[[0,-1j],[1j,0]],"z":[[1,0],[0,-1]],"s":[[1,0],[0,1j]],"t":[[1,0],[0,cmath.exp(1j*math.pi/4)]]}
def gate_mat(name,theta=0):
    if name in G: return G[name]
    c,s=math.cos(theta/2),math.sin(theta/2)
    if name=="rx": return [[c,-1j*s],[-1j*s,c]]
    if name=="ry": return [[c,-s],[s,c]]
    if name=="rz": return [[cmath.exp(-1j*theta/2),0],[0,cmath.exp(1j*theta/2)]]
    raise ValueError("unknown gate "+name)
def run(a):
    n=int(a["num_qubits"])
    if not 1<=n<=10: raise ValueError("num_qubits 1-10 free tier")
    dim=1<<n; state=[0j]*dim; state[0]=1+0j
    for g in a["gates"]:
        name=g["gate"].lower(); qs=g["qubits"]
        if name in ("cnot","swap"):
            c,t=qs; new=[0j]*dim
            for i,amp in enumerate(state):
                j=i
                if name=="cnot" and (i>>(n-1-c))&1: j=i^(1<<(n-1-t))
                if name=="swap":
                    bc,bt=(i>>(n-1-c))&1,(i>>(n-1-t))&1
                    j=i^( (bc^bt)<<(n-1-c) )^( (bc^bt)<<(n-1-t) ) if bc!=bt else i
                new[j]+=amp
            state=new; continue
        q=qs[0]; m=gate_mat(name,float(g.get("theta",0))); bit=1<<(n-1-q); new=[0j]*dim
        for i,amp in enumerate(state):
            if not i&bit:
                j=i|bit; new[i]+=m[0][0]*amp+m[0][1]*state[j]; new[j]+=m[1][0]*amp+m[1][1]*state[j]
        state=new
    probs={format(i,f"0{n}b"):abs(x)**2 for i,x in enumerate(state)}
    shots=int(a.get("shots",1024)); counts={}
    keys=list(probs); weights=[probs[k] for k in keys]
    for k in random.choices(keys,weights,k=shots): counts[k]=counts.get(k,0)+1
    return {"probabilities":{k:round(v,6) for k,v in probs.items() if v>1e-9},"counts":counts,"shots":shots,
      "honest_note":"Classical statevector simulation of CTT Quantum Engine circuits. No quantum hardware, no quantum speedup."}
def bell(a): return run({"num_qubits":2,"gates":[{"gate":"h","qubits":[0]},{"gate":"cnot","qubits":[0,1]}],"shots":a.get("shots",1024)})
def main(): serve("aera-quantum-mcp",TOOLS,{"run_circuit":run,"bell_state":bell})
if __name__=="__main__": main()
