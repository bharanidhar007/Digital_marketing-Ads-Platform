
import React, {useEffect, useState} from 'react';
import axios from 'axios';

export default function Messaging(){
  const [threads,setThreads]=useState([]);
  const [selected,setSelected]=useState(null);
  const [body,setBody]=useState('');
  const token = localStorage.getItem('token');
  useEffect(()=>{ fetchThreads(); },[]);
  const fetchThreads = ()=> axios.get((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/threads/', {headers:{Authorization: token? 'Bearer '+token : ''}}).then(r=> setThreads(r.data)).catch(()=>{});
  const openThread = (t)=> setSelected(t);
  const sendMessage = async ()=>{
    if(!selected) return;
    try{
      await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/messages/', {thread: selected.id, content: body}, {headers:{Authorization: token? 'Bearer '+token : ''}});
      setBody(''); fetchThreads();
    }catch(e){ alert('Send failed') }
  }
  return (<div style={{display:'flex'}}><div style={{flex:1,padding:10}}><h4>Selected Thread</h4></div><div style={{width:300, borderRight:'1px solid #ccc'}}><h3>Threads</h3>{threads.map(t=>(<div key={t.id} onClick={()=>openThread(t)} style={{padding:8,borderBottom:'1px solid #eee',cursor:'pointer'}}>{t.ad.title} - {t.buyer}</div>))}</div><div style={{flex:1,padding:10}}>{selected? <div><h3>{selected.ad.title}</h3><div>{selected.messages.map(m=>(<div key={m.id}><b>{m.sender}:</b> {m.content}</div>))}</div><textarea value={body} onChange={e=>setBody(e.target.value)}></textarea><br/><button onClick={sendMessage}>Send</button></div>: <div>Select a thread</div>}</div>) }


// WebSocket behavior: open when a thread is selected
import { useRef } from 'react';
export function useThreadSocket(selected, fetchThreads){
  const socketRef = useRef(null);
  React.useEffect(()=>{
    if(!selected) return;
    const token = localStorage.getItem('token');
    // Build ws url (assumes ASGI served at ws://localhost:8000)
    const ws_scheme = window.location.protocol === 'https:' ? 'wss' : 'ws';
    const token = localStorage.getItem('token'); const ws = new WebSocket(ws_scheme + '://' + window.location.hostname + (window.location.port? ':'+window.location.port: '') + '/ws/threads/' + selected.id + '/?token=' + token);
    socketRef.current = ws;
    ws.onmessage = (e)=>{ const data = JSON.parse(e.data); fetchThreads(); };
    ws.onopen = ()=> console.log('ws open');
    ws.onclose = ()=> console.log('ws closed');
    return ()=> ws.close();
  }, [selected]);
  return socketRef;
}
