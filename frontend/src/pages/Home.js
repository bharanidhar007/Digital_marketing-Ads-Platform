
import React, {useEffect, useState} from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';
export default function Home(){
  const [ads, setAds] = useState([]);
  useEffect(()=>{ axios.get((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/ads/').then(r=> setAds(r.data.results || [])).catch(()=>{}); },[]);
  return (<div><h2>Listings</h2>{ads.map(a=>(<div key={a.id}><Link to={'/ad/'+a.id}>{a.title}</Link> - ${a.price}</div>))}</div>)
}
