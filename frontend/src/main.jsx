import React, {useEffect, useMemo, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {Activity, Brain, Briefcase, CheckCircle, GraduationCap, Megaphone, RefreshCw, Rocket, Send, ShieldCheck, Users} from 'lucide-react';
import {BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, Radar, LineChart, Line} from 'recharts';
import {approveAsset, getAssets, getLatest, getPublishingQueue, publishAsset, runPulse} from './api/client';
import './styles.css';

function Card({label,value,icon}){return <div className="card"><div className="icon">{icon}</div><div><p>{label}</p><h2>{value ?? '-'}</h2></div></div>}
function Status({value}){return <span className={`status ${(value||'').replaceAll('_','-')}`}>{value}</span>}

function AgentTrace({trace=[]}){
  return <section className="panel"><h2>Agent Trace Timeline</h2><div className="timeline">{trace.map((t,i)=><div className="step" key={`${t.agent}-${i}`}><b>{i+1}. {t.agent}</b><span>{t.message}</span></div>)}</div></section>
}

function Signals({signals=[]}){
  return <section className="panel"><h2>AI Signals Table</h2><table><thead><tr><th>Signal</th><th>Source</th><th>Score</th><th>Audiences</th></tr></thead><tbody>{signals.slice(0,8).map(s=><tr key={s.id}><td>{s.title}</td><td>{s.source}</td><td><b>{s.final_score}</b></td><td>{(s.audience_hint||[]).join(', ')}</td></tr>)}</tbody></table></section>
}

function Research({items=[]}){
  return <section className="panel"><h2>Research Insights</h2><div className="assetGrid">{items.slice(0,6).map(r=><article className="mini" key={r.id}><h3>{r.title}</h3><p>{r.short_summary}</p><p><b>Why it matters:</b> {r.why_it_matters}</p><p><b>Risk:</b> {r.risk_compliance_concern}</p><p><b>Next:</b> {r.recommended_next_action}</p></article>)}</div></section>
}

function AssetsWorkspace({assets=[], onRefresh}){
  const [active,setActive]=useState(assets[0]?.asset_id || '');
  useEffect(()=>{ if(assets.length && !assets.find(a=>a.asset_id===active)) setActive(assets[0].asset_id); },[assets,active]);
  const asset=assets.find(a=>a.asset_id===active);
  async function approve(id){ await approveAsset(id); await onRefresh(); }
  async function publish(id){ await publishAsset(id); await onRefresh(); }
  return <section className="panel"><div className="row"><h2>Generated Assets Workspace</h2><button className="secondary" onClick={onRefresh}><RefreshCw size={16}/>Refresh</button></div><div className="tabs">{assets.map(a=><button className={active===a.asset_id?'active':''} onClick={()=>setActive(a.asset_id)} key={a.asset_id}>{a.asset_type}</button>)}</div>{asset && <article className="assetDetail"><div className="row"><div><h2>{asset.subject_or_title}</h2><p>{asset.target_audience} · {asset.channel} · <Status value={asset.status}/></p></div><div className="actions"><button disabled={asset.status==='approved'||asset.status==='published'} onClick={()=>approve(asset.asset_id)}><CheckCircle size={16}/>Approve</button><button disabled={asset.status!=='approved'} onClick={()=>publish(asset.asset_id)}><Send size={16}/>Publish</button></div></div><h3>Body</h3><pre>{asset.body}</pre><h3>Key messages</h3><ul>{(asset.key_messages||[]).map(m=><li key={m}>{m}</li>)}</ul><p><b>CTA:</b> {asset.call_to_action}</p><p><b>Personalization:</b> {asset.personalization_notes}</p><p><b>Source signals:</b> {(asset.source_signal_ids||[]).join(', ')}</p><p><b>Guardrail:</b> {asset.risk_notes}</p></article>}</section>
}

function PublishingQueue({queue=[]}){
  return <section className="panel"><h2>Publishing Queue</h2>{queue.length===0?<p>No queue yet.</p>:queue.map(q=><div className="pill" key={q.id}><b>{q.payload?.asset_type || q.asset_id}</b> → {q.payload?.channel || 'channel'} · <Status value={q.status}/></div>)}</section>
}

function App(){
  const [data,setData]=useState(null);
  const [assets,setAssets]=useState([]);
  const [queue,setQueue]=useState([]);
  const [loading,setLoading]=useState(false);
  const [err,setErr]=useState('');
  async function refreshAssets(){
    const a=await getAssets().catch(()=>({assets:[]}));
    const q=await getPublishingQueue().catch(()=>({queue:[]}));
    setAssets(a.assets || []); setQueue(q.queue || []);
  }
  useEffect(()=>{getLatest().then(d=>{if(d.kpis)setData(d)}).finally(refreshAssets)},[]);
  async function go(){setLoading(true);setErr('');try{const result=await runPulse();setData(result); await refreshAssets();}catch(e){setErr(e.message)}finally{setLoading(false)}}
  const k=data?.kpis||{};
  const top=(data?.top_signals||[]).slice(0,6);
  const heat=top.map(s=>({name:s.source, impact:s.business_impact, revenue:s.revenue_relevance, adoption:s.adoption_importance, urgency:s.strategic_urgency}));
  const workspaceAssets = assets.length ? assets : (data?.generated_assets || []);
  const queueItems = queue.length ? queue : (data?.publishing_plan || []).map((x,i)=>({id:i,status:x.status,payload:x}));
  return <main><section className="hero"><div><span className="badge">AI Pulse OS v2 · OpenAI-ready · Approval-gated</span><h1>AI Pulse OS</h1><h3>Autonomous Enterprise Intelligence & Influence Engine</h3><p>Discovers enterprise AI signals, researches why they matter, generates role-specific assets, queues approvals, simulates publishing, measures engagement, and recommends the next adoption loop.</p><button onClick={go} disabled={loading}>{loading?'Agents running...':'Run Weekly AI Pulse'}</button>{err&&<p className="err">{err}</p>}</div><div className="orb"><Brain size={90}/><span>Research → Influence → Approval → Adoption</span></div></section>
  {data && <><section className="grid cards"><Card label="AI signals" value={k.signals_discovered} icon={<Activity/>}/><Card label="Researched" value={k.signals_researched} icon={<Brain/>}/><Card label="High-impact" value={k.high_impact_opportunities} icon={<Rocket/>}/><Card label="Assets" value={k.campaign_assets_generated} icon={<Megaphone/>}/><Card label="Approval queue" value={k.approval_items} icon={<ShieldCheck/>}/><Card label="Estimated value" value={`$${(k.estimated_business_value||0).toLocaleString()}`} icon={<Briefcase/>}/><Card label="Learning gaps" value={k.learning_gaps_detected} icon={<GraduationCap/>}/><Card label="Audiences" value={k.targeted_audiences} icon={<Users/>}/></section>
  <AgentTrace trace={data.agent_trace}/>
  <section className="two"><Signals signals={data.top_signals}/><div className="panel"><h2>Business Impact View</h2><ResponsiveContainer width="100%" height={320}><RadarChart data={heat}><PolarGrid/><PolarAngleAxis dataKey="name"/><Radar dataKey="impact"/><Radar dataKey="revenue"/><Radar dataKey="adoption"/><Tooltip/></RadarChart></ResponsiveContainer></div></section>
  <Research items={data.researched_signals}/>
  <section className="two"><div className="panel"><h2>Audience Segmentation</h2>{Object.entries(data.audience_segments||{}).map(([a,ids])=><p key={a}><b>{a}</b>: {ids.length} signals</p>)}</div><div className="panel"><h2>Engagement Analytics</h2><ResponsiveContainer width="100%" height={280}><BarChart data={data.engagement_metrics}><XAxis dataKey="audience"/><YAxis/><Tooltip/><Bar dataKey="open_rate"/><Bar dataKey="click_rate"/></BarChart></ResponsiveContainer></div></section>
  <AssetsWorkspace assets={workspaceAssets} onRefresh={refreshAssets}/>
  <section className="two"><div><PublishingQueue queue={queueItems}/></div><div className="panel"><h2>Learning Recommendations</h2>{data.learning_recommendations.map(r=><div className="pill" key={r.role}><b>{r.role}</b> — {r.path_title || r.course} ({r.completion_rate}% complete). {r.recommendation}</div>)}</div></section>
  <section className="two"><div className="panel"><h2>Optimization Recommendations</h2><ol>{data.optimization_recommendations.map(r=><li key={r}>{r}</li>)}</ol></div><div className="panel"><h2>Adoption Signals Trend</h2><ResponsiveContainer width="100%" height={260}><LineChart data={data.engagement_metrics}><XAxis dataKey="audience"/><YAxis/><Tooltip/><Line dataKey="adoption_signals"/></LineChart></ResponsiveContainer></div></section>
  <section className="panel report"><h2>Executive Report</h2><pre>{data.executive_report}</pre></section></>}
  {!data && <section className="empty">Click the button to run the full autonomous workflow.</section>}
  </main>
}

createRoot(document.getElementById('root')).render(<App/>);
