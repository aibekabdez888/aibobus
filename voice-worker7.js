import { pipeline, env } from 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
env.allowLocalModels=false;
env.backends.onnx.wasm.numThreads=1;
let model;
self.onmessage=async ({data})=>{
 try{
  model ||= await pipeline('automatic-speech-recognition','onnx-community/whisper-tiny',{device:'wasm',dtype:'q8',progress_callback:p=>self.postMessage({status:'loading',progress:p.progress,file:p.file})});
  self.postMessage({status:'processing'});
  const result=await model(data.audio,{language:data.language,task:'transcribe',return_timestamps:false});
  self.postMessage({status:'done',text:result.text});
 }catch(e){self.postMessage({status:'error',message:String(e.message||e)})}
};