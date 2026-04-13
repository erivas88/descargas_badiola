import yt_dlp

#https://cdn.videocast.emeritus.org/mh_default_org/engage-player/5e2b9780-1a4d-4b96-aa14-475329cacc0b/ce181a60-7822-4dc2-a5b4-325185a56790/Santander_OpenAcademy_English_Audio_24.m3u8
#https://cdn.videocast.emeritus.org/mh_default_org/engage-player/523bfbbe-fa9e-416a-85c1-8f3453c848ff/1cca51fe-ad71-417e-ac1b-d60676d8c125/Santander_OpenAcademy_English_Audio_25.m3u8
https://cdn.videocast.emeritus.org/mh_default_org/engage-player/d00a8986-b6e5-4eca-b4ed-49be98757996/a53bf311-efa8-4dae-8e22-44c2ebef7b41/Santander_OpenAcademy_English_Audio_26.m3u8
https://cdn.videocast.emeritus.org/mh_default_org/engage-player/8cbb1b1a-7c93-4613-a246-ad5dd39a5a8d/57aa049c-d157-430b-aac7-8a6bec67b341/Santander_OpenAcademy_English_Audio_27.m3u8
https://cdn.videocast.emeritus.org/mh_default_org/engage-player/b455e47a-6388-41c8-9a70-d4053e30bfcb/bac121a6-3caf-49d3-8941-7d62f8b80e7e/Santander_OpenAcademy_English_Audio_28.m3u8
https://cdn.videocast.emeritus.org/mh_default_org/engage-player/109c4d5b-dbb4-490f-9244-b8dd59c0cd93/df5b0ed2-b537-4486-97f6-4aa1e27bdff1/Santander_OpenAcademy_English_Audio_29.m3u8
https://cdn.videocast.emeritus.org/mh_default_org/engage-player/6b0a6108-650a-4fef-bc12-d4deffd119e6/fd34eaa8-a237-42ff-bdad-36b6ba9539ec/Santander_OpenAcademy_English_Audio_30.m3u8
ydl_opts = {
    'outtmpl': 'Santander_OpenAcademy_English_Audio_23.mp4',
    'http_headers': {
        'User-Agent': 'Mozilla/5.0',
        'Referer': 'https://videocast.emeritus.org/'
    }
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])