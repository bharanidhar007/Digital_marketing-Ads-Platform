
import React, {useEffect,useState} from 'react'; import axios from 'axios'; import {useParams} from 'react-router-dom';
export default function AdDetail(){ const {id}=useParams(); const [ad,setAd]=useState(null); useEffect(()=>{ axios.get((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/ads/'+id+'/').then(r=> setAd(r.data)).catch(()=>{}) },[id]);
  const promote = async ()=>{
    const token = localStorage.getItem('token');
    try{
      const resp = await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/payments/stripe/create-checkout/', {ad_id: id, amount_cents: 500}, {headers: {Authorization: token? 'Bearer '+token : ''}});
      if(resp.data.url){ window.location.href = resp.data.url; }
    }catch(e){ alert('Payment start failed') }
  }
  const report = async ()=>{
    const token = localStorage.getItem('token');
    const reason = prompt('Reason for reporting (spam/fraud/other):');
    if(!reason) return;
    try{
      await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/moderation/reports/', {ad: id, reason, notes: ''}, {headers: {Authorization: token? 'Bearer '+token : ''}});
      alert('Reported. Admin will review.');
    }catch(e){ alert('Report failed') }
  }
  return (<div>{ad? <div><h2>{ad.title}</h2><div>{ad.description}</div><div>Price: ${ad.price}</div><button onClick={promote}>Promote (Featured)</button> <button onClick={report}>Report</button></div>: <div>Loading...</div>}</div>) }
