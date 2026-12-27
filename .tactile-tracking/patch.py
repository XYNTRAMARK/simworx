from pathlib import Path
def once(s,a,b):
 if s.count(a)!=1:raise ValueError('Expected single: '+a[:100])
 return s.replace(a,b,1)
def page(s,kind):
 version={'led':'led-v6-tactile-live','projection':'projection-v7-tactile-live'}[kind]
 if 'swTrackSnapshot' in s:raise ValueError('Already integrated')
 adapter=Path('.tactile-tracking/adapter.js').read_text().replace('__TYPE__',kind).replace('__VERSION__',version)
 s=once(s,'    let priceActivated=false,quoteReady=false,quoteSending=false;', '    let priceActivated=false,quoteReady=false,quoteSending=false;\n'+adapter)
 s=once(s,'      applyPriceGate();','      applyPriceGate();\n      swTrackSync();')
 # Capture deliberate quote request and server response; never send token/honeypot.
 s=once(s,"      try{const r=await fetch('/"+kind+"-configurator-quote-v"+('6' if kind=='led' else '7')+".php?action=quote'", "      const swTrackingRequest=swTrackQuoteRequest(payload);\n      try{const r=await fetch('/"+kind+"-configurator-quote-v"+('6' if kind=='led' else '7')+".php?action=quote'")
 s=once(s,"const data=await r.json();status.textContent=data.message", "const data=await r.json();swTrackQuoteResult(swTrackingRequest,payload,data,r.ok&&data.ok===true);status.textContent=data.message")
 return s
def report(s):
 # Updated projection page is a direct screen calculator, no room-confirmation stage.
 # Do not fabricate room activity or require a removed step to show actual activity.
 s=once(s,"  ['room','Confirmed room',e=>wiName(e)==='room_dimensions_entered'],\n","")
 return s
if __name__=='__main__':
 import sys
 p=Path(sys.argv[2]);Path(sys.argv[3]).write_text(report(p.read_text()) if sys.argv[1]=='report' else page(p.read_text(),sys.argv[1]))
