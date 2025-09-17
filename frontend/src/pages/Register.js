
import React, {useState} from 'react';
import axios from 'axios';
export default function Register(){
  const [username,setUsername]=useState(''); const [email,setEmail]=useState(''); const [password,setPassword]=useState('');
  const submit=()=>{ axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/auth/register/', {username,email, password}).then(r=> alert('Registered')).catch(e=> alert('Register failed')) }
  return (<div><h2>Register</h2><input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)}/><input placeholder='email' value={email} onChange={e=>setEmail(e.target.value)}/><input placeholder='password' type='password' value={password} onChange={e=>setPassword(e.target.value)}/><button onClick={submit}>Register</button></div>)
}
