"""Build the lessons and record checkpoints with the Java compiler in JDK 21."""
from pathlib import Path
import subprocess as sp, json, re, tempfile
data=[]
def add(title,kind,description,inputs,src):
    how,use,proof,cost,trap,question,answer,wrong,task=description.split('|')
    row=dict(title=title,kind=kind,group=group,how=how,use=use,proof=proof,cost=cost,trap=trap,q=question,answer=answer,wrong=wrong,task=task,cases=[])
    data.append(row)
    idx=len(data)
    for j,inp in enumerate(inputs.split(';')):
        name=f'D{idx}C{j}'
        lines=src.strip().replace('$',inp).splitlines()
        clean=['import java.util.*;', '', 'public class Main {']
        code=['import java.util.*;',f'class {name} {{',"""static void trace(int line,int[] a,int pos,Object msg){
          System.err.println(line+"|"+Arrays.toString(a)+"|"+pos+"|"+msg);
        }"""]
        for line in lines:
            bits=line.split('~')
            clean.append('  '+bits[0].rstrip())
            code.append(bits[0])
            if len(bits)>1:
                focus,arr,text=bits[1].split(';')
                code.append(f'trace({len(clean)-1},{arr or "a"},{focus or "-1"},{text});')
        clean.append('}')
        if 'view(' in str(code):
            if 'class Node' in src:
                code.append('static int[] view(Node n){ArrayList<Integer> x=new ArrayList<>();while(n!=null){x.add(n.value); n=n.next;}return x.stream().mapToInt(i->i).toArray();}')
            else: code.append('static int[] view(Collection<Integer> x){return x.stream().mapToInt(i->i).toArray();}')
        code.append('}')
        example=python[idx-1].replace('$',inp)
        markers=[i for i,line in enumerate(example.splitlines()) if '@' in line]
        java=[i+3 for i,line in enumerate(lines) if '~' in line]
        assert len(markers)==len(java), (title,markers,java)
        row['map']=dict(zip(java,markers))
        jobs.append(('\n'.join(code),name,row,inp,'\n'.join(clean)))
def lesson(title,kind,desc,values,body,extra=''):
    add(title,kind,desc,values,extra+'''
public static void main(String[] args) {
  int[] a = {$}; ~;;"Start with " + a.length + " entries."
'''+ '\n'.join('  '+line for line in body.strip().splitlines())+'\n}')
jobs=[]
exec(Path('examples.py').read_text())
exec(Path('dsa.py').read_text())
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'Record.java'
    path.write_text('\n'.join(c.replace('import java.util.*;','') if i else c for i,(c,*_) in enumerate(jobs)))
    sp.run(['java','-m','jdk.compiler/com.sun.tools.javac.Main',str(path)],check=True)
    def run(job):
        c,n,r,inp,display=job
        p=sp.run(['java','-cp',tmp,n],text=True,timeout=6,capture_output=True)
        if p.returncode: raise RuntimeError(n+' '+p.stderr)
        frames=[]
        for item in p.stderr.splitlines():
            line,a,f,msg=item.split('|',3)
            frames.append([int(line),json.loads(a),int(f),msg])
        assert len(frames)>1 and p.stdout.strip(),n
        frames.append([len(display.splitlines())-3,frames[-1][1],-1,"Output → "+p.stdout.strip()])
        example=python[data.index(r)].replace('$',inp).replace(' @','').strip()
        result=sp.check_output(['python','-c',example],text=True).strip()
        assert p.stdout.strip().lower()==result.lower(),(r['title'],inp,result,p.stdout)
        for fr in frames[:-1]:fr.append(r['map'][fr[0]])
        frames[-1].append(len(example.splitlines())-1)
        return dict(input=inp,code=display,py=example,frames=frames)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as pool:
        for job,result in zip(jobs,pool.map(run,jobs)):
            job[2]['cases'].append(result)
assert len(python)==len(data)
for index,expect in [(0,"16"),(6,"6"),(31,"true"),(33,"[0, 1, 1, 2, 2]"),(36,"[0, 4, 1, 2, 4]"),(37,"[0, 4, 1, 2, 4]"),(42,"7"),(47,"13")]:
    assert data[index]['cases'][0]['frames'][-1][3]=='Output → '+expect
for r in data:
    if r['group']=='Sorting':
        for c in r['cases']:
            assert json.loads(c['frames'][-1][3].split(' → ')[1])==sorted(map(int,c['input'].split(',')))
Path("public/dsa.js").write_text('const dsa='+json.dumps(data,ensure_ascii=False)+';')
for r in data:print(r['title'],*[c['frames'][-1][-1] for c in r['cases']])

