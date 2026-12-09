const potrace=require('potrace'), fs=require('fs');
potrace.trace(process.argv[2], {threshold:128, turdSize:400, optTolerance:1.2, alphaMax:1.1, optCurve:true}, (e,svg)=>{ if(e) throw e; fs.writeFileSync(process.argv[3], svg); });
