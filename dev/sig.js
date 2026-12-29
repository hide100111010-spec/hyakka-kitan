import{generateSecretKey,getPublicKey,finalizeEvent,verifyEvent}from'nostr-tools/pure';
const hex=b=>[...b].map(x=>x.toString(16).padStart(2,'0')).join(''),un=h=>Uint8Array.from(h.match(/../g),x=>parseInt(x,16));
globalThis.NSIG={key:()=>hex(generateSecretKey()),pub:k=>getPublicKey(un(k)),sign:(e,k)=>finalizeEvent(e,un(k)),ok:e=>{try{return verifyEvent(e);}catch(x){return false;}}};
