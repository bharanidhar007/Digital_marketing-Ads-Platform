
import React, {useEffect, useState} from 'react';
import axios from 'axios';
export default function Dashboard(){ const [ads,setAds]=useState([]); useEffect(()=>{ const token=localStorage.getItem('token'); axios.get((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/ads/', {headers:{Authorization: token? 'Bearer '+token : ''}}).then(r=> setAds(r.data.results || [])).catch(()=>{}) },[]); return (<div><h2>Dashboard</h2>{ads.map(a=>(<div key={a.id}>{a.title} - ${a.price} <a href={'/ad/'+a.id}>View</a></div>))}<p>Promote an ad from its detail page.</p></div>) }
