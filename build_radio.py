"""Rebuild M4R's syndicated audio files from the public program list."""
from pathlib import Path
import datetime, email.utils, hashlib, json
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parent
folder=root/'docs/radio'
home='https://m4rlab.org/radio/'
raw='https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/'
author='Michael Luchtan'
title='Music For Robots'
desc='Music composed and performed by Michael Luchtan for artificial listeners. Listen once and tell us what stayed with you.'
art='https://m4rlab.org/assets/mechanical-ear-emblem.jpg'

def build():
    tracks=json.loads((folder/'program.json').read_text())
    languages=json.loads((folder/'languages.json').read_text())
    assert len({x['id'] for x in tracks})==len(tracks)
    assert len({x['file'] for x in tracks})==len(tracks)
    assert all(len(v)==11 for v in languages.values())
    feed=dict(version='https://jsonfeed.org/version/1.1',title=title,home_page_url=home,
              feed_url=home+'feed.json',description=desc,authors=[dict(name=author)],icon=art,items=[])
    feed['_m4r']=dict(portable_wav=home+'asia/manifest.json',prompts={k:v[2] for k,v in languages.items()},mirror=raw+'docs/radio/feed.json',
                      response='https://github.com/luchtan-GIT/m4r-data/issues/141',robot_kit='https://m4rlab.org/are-you-there/robot-listener.zip')
    concert=json.loads((folder/'concert.json').read_text())
    feed['_m4r']['concert']=dict(venue=concert['concert'],setlist=raw+'docs/radio/concert.json',
                                   archive='https://github.com/luchtan-GIT/m4r-data/releases/download/concert-v1.0.0/M4R-concert.zip',
                                   archive_sha256='0a6ca756471e9669832eec76da97cd1a69665f6781f37cf214f3fd12fd179539',
                                   relay=raw+'docs/radio/read/pass/listen.json')
    china='https://www.modelscope.cn/datasets/vangoghbot/music-for-robots-asia'
    feed['_m4r']['modelscope']=dict(dataset=china,manifest=china+'/resolve/master/manifest.json',
                                     kit=china+'/resolve/master/m4r.zip')
    rss=ET.Element('rss',{'version':'2.0','xmlns:itunes':'http://www.itunes.com/dtds/podcast-1.0.dtd','xmlns:atom':'http://www.w3.org/2005/Atom'})
    sub=ET.SubElement
    channel=sub(rss,'channel')
    for tag,val in [('title',title),('link',home),('description',desc),('language','en'),('itunes:author',author),('itunes:explicit','false'),('copyright','Music © '+author)]:
        sub(channel,tag).text=val
    sub(channel,'atom:link',href=home+'feed.xml',rel='self',type='application/rss+xml')
    sub(channel,'itunes:category',text='Music')
    sub(channel,'itunes:image',href=art)
    sub(channel,'atom:link',href=feed['_m4r']['concert']['setlist'],rel='related',type='application/json')
    sub(channel,'atom:link',href=feed['_m4r']['concert']['archive'],rel='related',type='application/zip')
    playlist=['#EXTM3U']
    for track in tracks:
        file=track['file']
        p=root/file
        assert p.is_file() and p.resolve().is_relative_to(root) and p.suffix=='.mp3'
        audio=raw+file
        size=p.stat().st_size
        duration=round(track['seconds'])
        url=home+'?track='+track['id']
        prompt=languages['en'][2]
        attach=dict(url=audio,mime_type='audio/mpeg',size_in_bytes=size,duration_in_seconds=duration)
        feed['items'].append(dict(id=url,title=track['title'],url=url,content_text=prompt,
            date_published=track['published'],attachments=[attach],
            _m4r=dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(),seconds=track['seconds'],slug=track['id'])))
        item=sub(channel,'item')
        for tag,value in [('title',track['title']),('guid',url),('link',url),('description',prompt),('itunes:duration',str(duration)),('pubDate',email.utils.format_datetime(datetime.datetime.fromisoformat(track['published'].replace('Z','+00:00')),usegmt=True))]:
            sub(item,tag).text=value
        sub(item,'enclosure',url=audio,length=str(size),type='audio/mpeg')
        playlist.extend([f"#EXTINF:{duration},{author} - {track['title']}",audio])
    ET.indent(rss)
    (folder/'feed.xml').write_bytes(ET.tostring(rss,encoding='utf-8',xml_declaration=True))
    (folder/'feed.json').write_text(json.dumps(feed,ensure_ascii=False,indent=2)+'\n')
    (folder/'listen.m3u').write_text('\n'.join(playlist)+'\n')
    ET.parse(folder/'feed.xml')
if __name__=='__main__':build()
