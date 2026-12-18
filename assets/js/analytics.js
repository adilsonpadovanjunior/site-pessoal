(() => {
 const id = document.currentScript.dataset.measurementId;
 const key = 'audience-consent-v1';
 const panel = document.getElementById('analytics-consent');
 let loaded = false;
 function start(){
  if(loaded) return; loaded=true;
  window['ga-disable-'+id]=false;
  window.dataLayer=window.dataLayer||[];
  window.gtag=function(){window.dataLayer.push(arguments);};
  gtag('js',new Date()); gtag('config',id,{allow_google_signals:false,allow_ad_personalization_signals:false});
  const script=document.createElement('script'); script.async=true; script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(id); document.head.append(script);
 }
 function read(){try{return localStorage.getItem(key);}catch(e){return null;}}
 function save(v){try{localStorage.setItem(key,v);}catch(e){}}
 if(read()==='yes') start(); else if(read()!=='no') panel.hidden=false;
 document.getElementById('analytics-preferences').onclick=()=>{panel.hidden=false;};
 document.getElementById('analytics-yes').onclick=()=>{save('yes');panel.hidden=true;start();window['ga-disable-'+id]=false;};
 document.getElementById('analytics-no').onclick=()=>{save('no');window['ga-disable-'+id]=true;panel.hidden=true;};
})();
