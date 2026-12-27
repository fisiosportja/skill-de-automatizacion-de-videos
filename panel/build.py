import json,datetime,re
p=open('index.html').read()
c=''
for i,(n,s,w) in enumerate([('TikTok','res_tt','seguidores'),('Facebook','res_fb','seguidores'),('YouTube','res_yt','suscriptores')]):
    m=lambda f,d='kpi':f'<span data-draw="{d}" data-source="{s}" data-field="{f}" data-row="0">—</span>'
    c+=f'''<article class="r-card" id="red-{n.lower()}" data-embeddable>
<h2 class="r-h2 r-red"><i class="r-sw" data-i="{i}"></i>{n}</h2>
<p class="r-big">{m('seguidores')}</p>
<p class="r-sub">{w} · {m('cambio','cambio')} en 28 días</p>
<dl class="r-list"><dt>Vistas, 28 días</dt><dd>{m('vistas')}</dd><dt>Últimos 7 días</dt><dd>{m('vistas7')}</dd><dt>7 días anteriores</dt><dd>{m('vistas7antes')}</dd><dt>Interacciones, 28 días</dt><dd>{m('interacciones')}</dd></dl>
<p class="r-note">Datos hasta el {m('hasta','hasta')}</p>
</article>
'''
p=p.replace('@@CARDS@@',c)
json.dump({'text':p},open('page.json','w'))
Q={
'tt_dia':('TikTok por día','Vistas, interacciones y seguidores de tu cuenta de TikTok, día a día.','tiktok_organic',"date video_views likes comments shares total_followers_count videos_count"),
'tt_videos':('Videos de TikTok','Videos publicados en los últimos 28 días.','tiktok_organic',"video_id video_caption video_create_datetime video_views_count video_likes video_average_time_watched video_new_followers video_share_url"),
'fb_dia':('Página de Facebook por día','Vistas de video de 3 segundos o más, interacciones y seguidores.','facebook_organic',"date page_video_views page_post_engagements page_follows_daily"),
'fb_reels':('Reels de Facebook','Reels publicados en los últimos 28 días.','facebook_organic',"date reels_description reels_permalink_url fb_reels_total_plays post_video_avg_time_watched post_video_followers post_video_total_reactions"),
'yt_dia':('YouTube por día','Vistas e interacciones de tu canal, día a día.','youtube',"date views likes comments shares"),
'yt_subs':('Suscriptores de YouTube por día','Suscriptores ganados y perdidos cada día.','youtube',"date subscribers_gained_channel subscribers_lost_channel"),
'yt_canal':('Canal de YouTube','Total actual de suscriptores.','youtube',"channel_title subscriber_count"),
'yt_videos':('Videos de YouTube','Vistas de cada video en los últimos 28 días.','youtube',"video video_title published_at views likes average_view_duration subscribers_gained")}
for k,(t,d,con,f) in Q.items():
    json.dump({'title':t,'description':d,'source':{'kind':'call','connector':'Windsor.ai for Social Media','tool':'get_data','args':{'connector':con,'fields':f.split(),'date_preset':'last_28d'}}},open(k+'.json','w'))
json.dump({'title':'Panel de mis redes','lang':'es'},open('meta.json','w'))
