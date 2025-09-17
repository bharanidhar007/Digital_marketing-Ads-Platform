import '../../src/styles.css';

import React, {useState} from 'react';
import axios from 'axios';
export default function Login(){
  const socialLogin = (provider)=>{ window.location.href = (process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/auth/allauth/social/' + provider + '/login/'; }
  const [username,setUsername]=useState(''); const [password,setPassword]=useState('');
  const submit=()=>{ axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/auth/token/', {username,password}).then(r=>{ localStorage.setItem('token', r.data.access); alert('Logged in'); }).catch(e=> alert('Login failed')) }
  return (<div className='container'><h2>Login</h2><div className='card'><button onClick={()=>socialLogin('google')}>Continue with Google</button> <button onClick={()=>socialLogin('facebook')}>Continue with Facebook</button></div><input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)}/><input placeholder='password' type='password' value={password} onChange={e=>setPassword(e.target.value)}/><button onClick={submit}>Login</button></div>)
}
