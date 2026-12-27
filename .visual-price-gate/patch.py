"""Targeted patch for the two active public tactile configurators."""
import re
from pathlib import Path
PAGES={'led':'led-screen-configurator.html','projection':'projection-screen-configurator.html'}
MARKER='sw-screen-price-gate-v1'
def once(s,a,b):
 if s.count(a)!=1:raise ValueError('Expected exactly one occurrence of '+a[:120])
 return s.replace(a,b,1)
def patch(s,kind):
 if MARKER in s:raise ValueError('Price gate already installed')
 if 'sw-mesh-data' not in s or 'sw-quote-form' not in s:raise ValueError('Not the approved tactile page')
 # Zero all calculated totals in the original HTML to avoid a flash before JavaScript.
 s,n=re.subn(r'(<strong\s+id="(?:sw-price|sw-structure|sw-item-[^"]+)"[^>]*>)[^<]*(</strong>)',r'\g<1>€0\2',s)
 if n!=(9 if kind=='led' else 7):raise ValueError('Unexpected calculated price element count: '+str(n))
 s=once(s,'<div class="dims">','''<div class="screen-design-instruction" id="sw-screen-price-gate-v1"><h2>Design your perfect screen by manipulating the dimensions below.</h2><p id="sw-size-price-hint" role="status" aria-live="polite">Adjust a screen dimension to calculate your estimate.</p></div>
    <div class="dims">''')
 s=once(s,'    #sw-tactile-select .dim-card{','''    #sw-tactile-select .screen-design-instruction{margin:15px 12px 5px;color:#fff}
    #sw-tactile-select .screen-design-instruction h2{font-size:16px;line-height:1.35;font-weight:700;margin:0}
    #sw-tactile-select .screen-design-instruction p{font-size:12px;color:#ffcb54;margin:5px 0 0;line-height:1.35}
    #sw-tactile-select .screen-design-instruction p[hidden]{display:none}
    @media(min-width:900px){#sw-tactile-select .screen-design-instruction{margin:18px 0 0}#sw-tactile-select .screen-design-instruction h2{font-size:18px}}
    #sw-tactile-select .dim-card{''')
 s=once(s,'    const bounds={d:', '''    let priceActivated=false,quoteReady=false,quoteSending=false;
    function updateQuoteGate(){$('#sw-send').disabled=!priceActivated||!quoteReady||quoteSending;}
    function applyPriceGate(){
      $('#sw-size-price-hint').hidden=priceActivated;
      if(!priceActivated){
        root.querySelectorAll('#sw-structure,#sw-price,[id^="sw-item-"]').forEach(e=>e.textContent='€0');
        if($('#sw-pitch-change'))$('#sw-pitch-change').textContent=$('#sw-pitch-change').textContent.replace('; estimate updated.','.');
        for(const b of root.querySelectorAll('[data-choice="pitch"],[data-choice="spares"]:not([data-value="0"]):not([data-value="custom"])')){
          const price=b.querySelector('.choice-price');if(price&&b.dataset.value!=='p2.5')price.textContent='Price after sizing';
        }
      }
      updateQuoteGate();
    }
    const bounds={d:''')
 s=once(s,'if(next!==state[k]){state[k]=next;sync();}','if(next!==state[k]){state[k]=next;if(["d","a","h","b"].includes(k))priceActivated=true;sync();}')
 # All existing pricing and rendering code stays unchanged before the gate.
 s=once(s,"      root.querySelectorAll('[data-dim]').forEach(b=>{const on=String(b.dataset.dim===state.mode);","      applyPriceGate();\n      root.querySelectorAll('[data-dim]').forEach(b=>{const on=String(b.dataset.dim===state.mode);")
 s=once(s,"$('#sw-reset').onclick=()=>{","$('#sw-reset').onclick=()=>{priceActivated=false;")
 s=once(s,"<button type=\"submit\" id=\"sw-send\">","<button type=\"submit\" id=\"sw-send\" disabled>")
 s=once(s,"sendButton.disabled=true;\n    async function initQuote()", "updateQuoteGate();\n    async function initQuote()")
 s=once(s,"$('#sw-quote-token').value=data.token;sendButton.disabled=false;quoteStatus.textContent='';","$('#sw-quote-token').value=data.token;quoteReady=true;updateQuoteGate();quoteStatus.textContent='';")
 s=once(s,"if(btn.disabled)return;btn.disabled=true;status.textContent='Sending your estimate…';","if(btn.disabled||!priceActivated||!quoteReady)return;quoteSending=true;updateQuoteGate();status.textContent='Sending your estimate…';")
 s=once(s,"finally{btn.disabled=false;}","finally{quoteSending=false;updateQuoteGate();}")
 if kind=='led':
  # Keep prose in the correct state if a selection was automatically changed before sizing.
  s=once(s,"+' selected automatically; estimate updated.';","+' selected automatically'+(priceActivated?'; estimate updated.':'.');")
 if s.count(MARKER)!=1:raise ValueError('Price gate marker not unique')
 return s
if __name__=='__main__':
 import sys
 kind=sys.argv[1];Path(sys.argv[3]).write_text(patch(Path(sys.argv[2]).read_text(),kind))
