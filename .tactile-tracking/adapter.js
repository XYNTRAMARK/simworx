    // Existing consent-aware first-party reporting; no new analytics destination.
    let swTrackPrevious=null,swTrackTimer=0,swTrackSession='',swTrackCompleted='',swTrackConfigId=null,swTrackNewPending=false;
    const swTrackType='__TYPE__',swTrackVersion='__VERSION__';
    function swTrackSdk(){const sdk=window.SimworxIntelligence;return sdk&&sdk.getContext().enabled===true?sdk:null;}
    function swTrackSnapshot(){
      const model=$('#sw-model-type'),label=model.selectedOptions[0]?.textContent||model.value;
      const category=({ 'light-twin':'General Aviation',helicopter:'Helicopter',fighter:'Fighter',airliner:'Airliner',car:'Racing'})[model.value]||'Other';
      const price=priceActivated?Number($('#sw-price').textContent.replace(/[^0-9.]/g,'')):null;
      const options=Object.fromEntries([...root.querySelectorAll('[data-choice]')].map(b=>b.dataset.choice).filter((v,i,a)=>a.indexOf(v)===i).map(k=>[k,$('#sw-'+k).value]));
      if(options.spares==='custom')options.customSpares=Number($('#sw-custom-spares').value)||5;
      return {configurator_type:swTrackType,configurator_version:swTrackVersion,screen_type:'curved',diameter:state.d,screen_height:state.h-state.b,horizontal_fov:state.a,screen_bottom:state.b,screen_top:state.h,dimensions_unit:'m',simulator_model_id:model.value,simulator_model:label,simulator_category:category,simulator_x:state.cx,simulator_z:state.cz,pixel_pitch:options.pitch||null,projector_type:options.projectors||null,screen_enclosure:options.enclosure||null,price_total:Number.isFinite(price)?price:null,estimated_price:Number.isFinite(price)?price:null,price_status:priceActivated?'indicative_estimate':'not_sized',price_basis:'displayed_configurator_estimate',projector_models:options.projectors&&options.projectors!=='none'?[options.projectors]:[],projector_count:options.projectors&&options.projectors!=='none'?3:0,currency:'EUR',options,price_active:priceActivated};
    }
    function swTrackFingerprint(p){return JSON.stringify([p.diameter,p.screen_top,p.screen_bottom,p.horizontal_fov,p.simulator_model_id,p.simulator_x,p.simulator_z,p.options]);}
    function swTrackBaseline(){try{const sdk=swTrackSdk();if(!sdk){swTrackPrevious=null;swTrackSession='';swTrackCompleted='';swTrackConfigId=null;swTrackNewPending=false;return;}const id=sdk.getContext().session_id;if(swTrackSession!==id){swTrackSession=id;swTrackPrevious=swTrackSnapshot();swTrackCompleted='';swTrackConfigId=null;swTrackNewPending=false;sdk.openConfigurator(swTrackType,swTrackVersion);}}catch(_){}}
    function swTrackComplete(sdk,p,basis){
      if(!p.price_active)return null;
      const key=swTrackFingerprint(p);
      if(swTrackCompleted===key||swTrackCompleted&&basis==='indicative_price_displayed')return swTrackConfigId;
      if(swTrackCompleted)sdk.newConfiguration();
      sdk.step('screen_configuration_completed',{...p,completion_basis:basis});
      sdk.step(swTrackType==='led'?'price_viewed':'price_or_spec_viewed',{...p,review_basis:basis});
      const raw={configurator_type:swTrackType,configurator_version:swTrackVersion,configuration:{geometry:'curved',diameter:p.diameter,horizontalFov:p.horizontal_fov,viewableHeight:p.screen_height,screenBottom:p.screen_bottom,overallHeight:p.screen_top,simulatorType:p.simulator_model_id,showSimulator:true,pixelPitch:p.pixel_pitch,...p.options},dimensions:{diameter:p.diameter,area:Math.PI*p.diameter*p.horizontal_fov/360*p.screen_height,viewableHeight:p.screen_height,overallHeight:p.screen_top,screenBottom:p.screen_bottom},pricing:{total:p.price_total,currency:'EUR',status:'indicative estimate'}};
      swTrackConfigId=sdk.completeConfiguration(raw,{...p,completion_basis:basis});
      swTrackCompleted=key;return swTrackConfigId;
    }
    let swTrackChangeTimer=0;
    function swTrackSync(){
      try{swTrackBaseline();clearTimeout(swTrackChangeTimer);swTrackChangeTimer=setTimeout(swTrackObserve,250);}catch(_){}
    }
    function swTrackObserve(){
      try{
        const sdk=swTrackSdk();if(!sdk){swTrackBaseline();return;}
        swTrackBaseline();const p=swTrackSnapshot(),before=swTrackPrevious;swTrackPrevious=p;
        if(!before||swTrackFingerprint(before)===swTrackFingerprint(p)&&before.price_active===p.price_active)return;
        if(!p.price_active&&before.price_active){clearTimeout(swTrackTimer);swTrackCompleted='';swTrackConfigId=null;swTrackNewPending=true;sdk.trackEvent('configurator_reset',p);return;}
        if(swTrackNewPending){sdk.newConfiguration();swTrackNewPending=false;}
        sdk.startConfigurator(swTrackType,swTrackVersion);
        if(p.simulator_model_id!==before.simulator_model_id){sdk.step('simulator_model_selected',p);sdk.step('simulator_category_selected',p);}
        if(p.simulator_x!==before.simulator_x||p.simulator_z!==before.simulator_z)sdk.step('simulator_positioned',p);
        if(p.diameter!==before.diameter||p.screen_top!==before.screen_top||p.screen_bottom!==before.screen_bottom)sdk.step('screen_dimensions_changed',p);
        if(p.horizontal_fov!==before.horizontal_fov)sdk.step('screen_fov_changed',p);
        if(p.pixel_pitch!==before.pixel_pitch)sdk.step('pixel_pitch_selected',p);
        if(p.projector_type!==before.projector_type)sdk.step('projector_type_selected',p);
        if(p.screen_enclosure!==before.screen_enclosure)sdk.step('screen_geometry_selected',p);
        if(JSON.stringify(p.options)!==JSON.stringify(before.options))sdk.step('configuration_option_selected',p);
        clearTimeout(swTrackTimer);
        if(p.price_active){swTrackTimer=setTimeout(()=>{try{const current=swTrackSdk();if(!current)return;const snap=swTrackSnapshot();if(snap.price_active)swTrackComplete(current,snap,'indicative_price_displayed');current.flush();}catch(_){}},1100);}
      }catch(_){}
    }
    function swTrackQuoteRequest(payload){
      try{
        const sdk=swTrackSdk();if(!sdk)return null;clearTimeout(swTrackTimer);swTrackBaseline();if(swTrackNewPending){sdk.newConfiguration();swTrackNewPending=false;}
        const p=swTrackSnapshot(),id=swTrackComplete(sdk,p,'valid_quote_form_submitted');
        const props={...p,configuration_id:id||undefined,copy_action:'email',contact_preference:payload.contact==='yes'?'contact_requested':'info_only',outcome:'requested'};
        sdk.identify({email:payload.email,configuration_id:id||undefined},props);sdk.trackEvent('configuration_copy_requested',props);sdk.flush();return props;
      }catch(_){return null;}
    }
    function swTrackQuoteResult(props,payload,data,accepted){
      try{const sdk=swTrackSdk();if(!sdk||!props)return;
        const result={...props,outcome:accepted?'accepted':'failed',mail_submission_accepted:accepted,delivery_confirmed:false,quote_reference:data.reference||null};
        sdk.trackEvent(accepted?'configuration_emailed':'configuration_email_failed',result);
        if(accepted&&payload.contact==='yes')sdk.trackEvent('enquiry_submitted',result);
        sdk.flush();
      }catch(_){}
    }
    window.addEventListener('simworx:intelligence-ready',swTrackBaseline);
    window.addEventListener('simworx:intelligence-consent',swTrackBaseline);
