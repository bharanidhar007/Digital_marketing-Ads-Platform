
import React, {useState} from 'react';
import axios from 'axios';

export default function CreateAd(){
  const [title,setTitle]=useState(''); const [desc,setDesc]=useState(''); const [price,setPrice]=useState('');
  const [file,setFile]=useState(null); const [preview,setPreview]=useState(null);
  const submit=async ()=>{
    try{
      const token = localStorage.getItem('token');
      // create ad
      const resp = await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/ads/', {title, description:desc, price}, {headers: {Authorization: token? 'Bearer '+token : ''}});
      const adId = resp.data.id;
      if(file){
        // request presign
        const pres = await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/s3/presign/', {filename: file.name}, {headers: {Authorization: token? 'Bearer '+token : ''}});
        const {url, fields, key} = pres.data;
        const formData = new FormData();
        Object.keys(fields).forEach(k=> formData.append(k, fields[k]));
        formData.append('file', file);
        // upload to S3
        await fetch(url, {method:'POST', body: formData});
        // finalize: inform backend to create AdImage
        await axios.post((process.env.REACT_APP_API_URL||'http://localhost:8000') + '/api/ads/s3/finalize/', {key: key, ad: adId}, {headers: {Authorization: token? 'Bearer '+token : ''}});
      }
      alert('Ad created: '+adId);
    }catch(e){ console.error(e); alert('Failed to create ad') }
  }
  return (<div><h2>Create Ad</h2><input placeholder='title' value={title} onChange={e=>setTitle(e.target.value)}/><br/><textarea placeholder='description' value={desc} onChange={e=>setDesc(e.target.value)}/><br/><input placeholder='price' value={price} onChange={e=>setPrice(e.target.value)}/><br/><input type='file' onChange={e=>{ setFile(e.target.files[0]); setPreview(URL.createObjectURL(e.target.files[0])); }}/><br/><button onClick={submit}>Create & Upload</button>{preview && <div><h4>Preview</h4><img src={preview} style={{maxWidth:300}}/></div>}</div>)
}
