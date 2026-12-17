import os
import shutil
import json
from pathlib import Path
import sys

# 🔧 Usage: python generate_wrappers.py <root_directory>
if len(sys.argv) != 2:
    print("Usage: python generate_wrappers.py <root_directory>")
    sys.exit(1)

ROOT = Path(sys.argv[1])

# Shared files are common to both
SHARED_DIR = ROOT / "wrappers_shared"

# Categories: separate categories
CATEGORIES_DIRS = {
    "wrapper": "wrappers",
    "extension": "extensions",
    "msedge": "msedge",
}

# Icons: separate dirs for wrappers vs extensions
ICONS_DIRS = {
    "wrapper": ROOT / "docs" / "store" / "icons" / "wrappers",
    "extension": ROOT / "docs" / "store" / "icons" / "extensions",
    "msedge": ROOT / "docs" / "store" / "icons" / "msedge",
}

# Output: separate dirs for wrappers vs extensions
OUTPUT_DIRS = {
    "wrapper": ROOT / "docs" / "wrappers",
    "extension": ROOT / "docs" / "extensions",
    "msedge": ROOT / "docs" / "msedge",
}

WRAPPERS = [
  { "name": "Weather & Climate", "url": "https://weather-and-climate.com", "keyify_name": "weatherclimate", "apptype": "msedge" },
  { "name": "Zoom Earth", "url": "https://zoom.earth" },
  { "name": "GBMB", "url": "https://www.gbmb.org" },
  { "name": "Base64.Guru", "url": "https://base64.guru", "keyify_name": "base64guru" },
  { "name": "Palform", "url": "https://palform.app" },
  { "name": "CloudConvert", "url": "https://cloudconvert.com" },
  { "name": "RealFaviconGenerator", "url": "https://realfavicongenerator.net", "apptype": "msedge" },
  { "name": "iLoveSVG", "url": "https://www.ilovesvg.com" },
  { "name": "ImageDone", "url": "https://imagedone.com" },
  { "name": "CVS", "url": "https://www.cvs.com" },
  { "name": "Whirlpool", "url": "https://www.whirlpool.com" },
  { "name": "Android Authority", "url": "https://www.androidauthority.com", "keyify_name": "androidauthority"},
  { "name": "IPRoyal", "url": "https://iproyal.com" },
  { "name": "WIRED", "url": "https://www.wired.com" },
  { "name": "Interesting Engineering", "url": "https://interestingengineering.com" },
  { "name": "armrepo.ver.lt", "url": "https://armrepo.ver.lt","keyify_name": "armrepoverlt", "icon": "msstore.webp" },
  { "name": "Internet Archive", "url": "https://archive.org", "keyify_name": "archive" },
  { "name": "APK Premier", "url": "https://apkpremier.com", "keyify_name": "apkpremier" },
  { "name": "App Store", "url": "https://apps.apple.com", "keyify_name": "appleappstore" },
  { "name": "AppAdvice", "url": "https://appadvice.com" },
  { "name": "BTSOW", "url": "https://tellme.pw/bts" },
  { "name": "The Pirate Bay", "url": "https://thepiratebay.org" },
  { "name": "PrivacyPack", "url": "https://privacypack.org" },
  { "name": "IPTV 直播源", "url": "https://iptv.hacks.tools", "keyify_name": "iptvtools", "apptype": "msedge" },
  { "name": "OpenSubtitles", "url": "ttps://www.opensubtitles.com" },
  { "name": "StreamVaults", "url": "https://streamvaults.ru", "apptype": "msedge" },
  { "name": "无忧书城", "url": "https://www.wyshu.com", "keyify_name": "wyshu" },
  { "name": "漫画库", "url": "https://www.jiasenongye.com", "keyify_name": "jiasenongye", "icon": "../../logo/logo.webp" },
  { "name": "漫画柜", "url": "https://www.manhuagui.com", "keyify_name": "manhuagui" },
  { "name": "漫画柜 (手机版)", "url": "https://m.manhuagui.com", "keyify_name": "manhuagui_mobile", "icon": "manhuagui.webp" },
  { "name": "FreeVideoSplitter", "url": "https://freevideosplitter.org", "apptype": "msedge" },
  { "name": "PBS News", "url": "https://www.pbs.org/newshour", "apptype": "msedge", "icon": "pbsnews.webp" },
  { "name": "Chips and Cheese", "url": "https://chipsandcheese.com", "apptype": "msedge" },
  { "name": "Laptop Mag", "url": "https://www.laptopmag.com", "apptype": "msedge" },
  { "name": "Level1Techs", "url": "https://level1techs.com" },
  { "name": "Gamers Nexus", "url": "https://gamersnexus.net" },
  { "name": "Beebom", "url": "https://beebom.com" },
  { "name": "FOSS Force", "url": "https://fossforce.com" },
  { "name": "FOSS Daily", "url": "https://foss-daily.org", "apptype": "msedge" },
  { "name": "Tom's Guide", "url": "https://www.tomsguide.com", "keyify_name": "tomsguide" },
  { "name": "9to5Google", "url": "https://9to5google.com", "keyify_name": "ninetofivegoogle" },
  { "name": "PC Gamer", "url": "https://www.pcgamer.com" },
  { "name": "VideoCardz", "url": "https://videocardz.com" },
  { "name": "MakeUseOf", "url": "https://www.makeuseof.com" },
  { "name": "PCGuide" , "url": "https://www.pcguide.com"},
  { "name": "The Register" , "url": "https://www.theregister.com"},
  { "name": "Gizmodo" , "url": "https://gizmodo.com", "apptype": "msedge"},
  { "name": "VentureBeat" , "url": "https://venturebeat.com" },
  { "name": "iPhone in Canada" , "url": "https://www.iphoneincanada.ca" },
  { "name": "GSMArena" , "url": "https://www.gsmarena.com" },
  { "name": "Influencersplace", "url": "https://influencersplace.com" },
  { "name": "Zscalar", "url": "https://www.zscaler.com"},
  { "name": "Business Standard", "url": "https://www.business-standard.com" },
  { "name": "Cryptopolitan", "url": "https://www.cryptopolitan.com" },
  { "name": "Copilot", "url": "https://copilot.microsoft.com", "apptype": "msedge" },
  { "name": "perplexity", "url": "https://www.perplexity.ai" },
  { "name": "G2 AI", "url": "https://ai.g2.com" },
  { "name": "Duck.ai", "url": "https://duck.ai", "apptype": "msedge", "keyify_name": "duckai" },
  { "name": "Komo AI", "url": "https://komo.ai", "apptype": "msedge" },
  { "name": "Tencent Yuanbao", "url": "https://yuanbao.tencent.com/chat" },
  { "name": "豆包", "url": "https://www.doubao.com/chat", "keyify_name": "doubao" },
  { "name": "Алиса", "url": "https://alice.yandex.ru", "keyify_name": "alice"},
  { "name": "文心助手", "url": "https://chat.baidu.com", "keyify_name": "wenxin", "apptype": "msedge"},
  { "name": "蚂蚁阿福", "url": "https://chat.antafu.com/?source=https://pwa-store-7x5.pages.dev", "keyify_name": "antafu", "apptype": "msedge"},
  { "name": "Aizex", "url": "https://aizex.net" },
  { "name": "Should I Answer", "url": "https://www.shouldianswer.com", "keyify_name": "shouldianswer" },
  { "name": "stack.watch", "url": "https://stack.watch", "keyify_name": "stackwatch" },
  { "name": "Digital Survival Challenge", "url": "https://digital-survival-challenge-beta.vercel.app", "keyify_name": "digitalsurvival" },
  { "name": "PrivSec", "url": "https://privsec.dev" },
  { "name": "CyberPress", "url": "https://cyberpress.org", "apptype": "msedge" },
  { "name": "CVEDetails", "url": "https://www.cvedetails.com" },
  { "name": "SANS Internet Storm Center", "url": "https://isc.sans.edu", "keyify_name": "sans_isc", "apptype": "msedge" },
  { "name": "CVE Program", "url": "https://www.cve.org", "keyify_name": "cve_program", "apptype": "msedge" },
  { "name": "Have I Been Pwned", "url": "https://haveibeenpwned.com", "keyify_name": "hibp", "apptype": "msedge" },
  { "name": "NIST Time", "url": "https://www.time.gov", "keyify_name": "timegov" },
  { "name": "aTimeLogger", "url": "https://app.atimelogger.com" },
  { "name": "Microsoft Account", "url": "https://account.microsoft.com", "icon": "microsoft.webp" },
  { "name": "Microsoft Partner", "url": "https://partner.microsoft.com", "icon": "microsoft.webp" },
  { "name": "MSN", "url": "https://www.msn.com" },
  { "name": "Bing", "url": "https://www.bing.com" },
  { "name": "Bing Videos", "url": "https://www.bing.com/videos", "icon": "bing.webp" },
  { "name": "Bing Maps", "url": "https://www.bing.com/maps", "icon": "bing.webp" },
  { "name": "Bing Images", "url": "https://www.bing.com/images", "icon": "bing.webp" },
  { "name": "Bing News", "url": "https://www.bing.com/news", "icon": "bing.webp" },
  { "name": "Bing Shop", "url": "https://www.bing.com/shop", "icon": "bing.webp" },
  { "name": "Bing Travel", "url": "https://www.bing.com/travel", "icon": "bing.webp" },
  { "name": "Bing Flights", "url": "https://www.bing.com/flights", "icon": "bing.webp" },
  { "name": "Microsoft Edge Add-ons", "url": "https://microsoftedge.microsoft.com/addons", "icon": "msedge.webp", "keyify_name": "msedgeaddons" },
  { "name": "Microsoft News", "url": "https://news.microsoft.com", "icon": "microsoft.webp" },
  { "name": "Microsoft Edge Download", "url": "https://www.microsoft.com/en-us/edge/download", "keyify_name": "edge_download", "icon": "msedge.webp" },
  { "name": "OneNote", "url": "https://onenote.cloud.microsoft" },
  { "name": "Killed by Microsoft", "url": "https://killedbymicrosoft.info"},
  { "name": "CCTV", "url": "https://tv.cctv.com" },
  { "name": "ifeng", "url": "https://www.ifeng.com" },
  { "name": "观察者网", "url": "https://www.guancha.cn", "keyify_name": "guanchazhe" },
  { "name": "乌有之乡", "url": "https://www.wyzxwk.com", "keyify_name": "wuyouzhixiang" },
  { "name": "红歌会", "url": "https://www.szhgh.com", "keyify_name": "honggehui" },
  { "name": "新语丝", "url": "https://xinyusi.org", "keyify_name": "xinyusi" },
  { "name": "21经济", "url": "https://www.21jingji.com", "keyify_name": "21jingji", "apptype": "msedge" },
  { "name": "조선일보", "url": "https://www.chosun.com", "keyify_name": "thechosundaily" },
  { "name": "cppreference", "url": "https://en.cppreference.com" },
  { "name": "JavaBook", "url": "https://javabook.mccue.dev" },
  { "name": "MOOC.fi", "url": "https://www.mooc.fi", "keyify_name": "moocfi" },
  { "name": "JSLinux", "url": "https://bellard.org/jslinux" },
  { "name": "OpenCode", "url": "https://opencode.ai", "apptype": "msedge" },
  { "name": "Repology", "url": "https://repology.org" },
  { "name": "Repology: glibc", "url": "https://repology.org/project/glibc/versions", "keyify_name": "repology_glibc", "icon": "repology.webp" },
  { "name": "Compiler Explorer", "url": "https://godbolt.org", "keyify_name": "godbolt" },
  { "name": "linux.die", "url": "https://linux.die.net" },
  { "name": "MMO Champion", "url": "https://www.mmo-champion.com", "keyify_name": "mmo-champion" },
  { "name": "Target", "url": "https://www.target.com" },
  { "name": "TED", "url": "https://www.ted.com" },
  { "name": "SafeReddit", "url": "https://safereddit.com" },
  { "name": "Bluesky", "url": "https://bsky.app", "apptype": "msedge" },
  { "name": "Discord", "url": "https://discord.com/app", "apptype": "msedge" },
  { "name": "Loops.video", "url": "https://loops.video", "apptype": "msedge" },
  { "name": "Piefed", "url": "https://piefed.social", "apptype": "msedge" },
  { "name": "Mail.ru", "url": "https://mail.ru", "keyify_name": "mailru", "apptype": "msedge" },
  { "name": "Zoosk", "url": "https://zoosk.com" },
  { "name": "eHarmony", "url": "https://www.eharmony.com" },
  { "name": "ShareChat", "url": "https://sharechat.com" },
  { "name": "Дзен", "url": "https://dzen.ru", "keyify_name": "dzenru" },
  { "name": "Kick", "url": "https://kick.com", "apptype": "msedge" },
  { "name": "Ko-fi", "url": "https://ko-fi.com", "keyify_name": "kofi" },
  { "name": "Vimeo", "url": "https://vimeo.com" },
  { "name": "Zulip", "url": "https://zulip.com" },
  { "name": "Spaccamient", "url": "https://spacc-inc.github.io/Spaccamient" },
  { "name": "NewPipe", "url": "https://newpipe.net", "apptype": "msedge" },
  { "name": "Dailymotion", "url": "https://www.dailymotion.com" },
  { "name": "Feishu Video Conference", "url": "https://vc.feishu.cn/w", "apptype": "msedge", "keyify_name": "feishu_vc", "icon": "feishu.webp" },
  { "name": "9GAG", "url": "https://9gag.com", "keyify_name": "ninegag", "apptype": "msedge" },
  { "name": "Kook", "url": "https://www.kookapp.cn/app/" },
  { "name": "Tieba", "url": "https://tieba.baidu.com" },
  { "name": "Chase", "url": "https://chase.com", "apptype": "msedge" },
  { "name": "Chase (Sign in)", "url": "https://secure.chase.com", "keyify_name": "chasesignin", "icon": "../msedge/chase.webp" },
  { "name": "Termux", "url": "https://termux.dev" },
  { "name": "iHeart", "url": "https://www.iheart.com", "apptype": "msedge" },
  { "name": "Plyric", "url": "https://plyric.com" },
  { "name": "Lyrics on Demand", "url": "https://www.lyricsondemand.com" },
  { "name": "Best Buy", "url": "https://www.bestbuy.com" },
  { "name": "Alibaba", "url": "https://www.alibaba.com" },
  { "name": "BigGo", "url": "https://biggo.com" },
  { "name": "Walmart", "url": "https://www.walmart.com" },
  { "name": "The Home Depot", "url": "https://www.homedepot.com", "keyify_name": "homedepot" },
  { "name": "WarcraftLogs", "url": "https://www.warcraftlogs.com" },
  { "name": "Raider.IO", "url": "https://raider.io", "keyify_name": "raiderio" },
  { "name": "MapleStory", "url": "https://www.nexon.com/maplestory" },
  { "name": "Doordash", "url": "https://www.doordash.com" },
  { "name": "Safeway", "url": "https://www.safeway.com" },
  { "name": "Dollar Tree", "url": "https://www.dollartree.com" },
  { "name": "Dollar General", "url": "https://www.dollargeneral.com" },
  { "name": "Costco", "url": "https://www.costco.com" },
  { "name": "Lyft", "url": "https://www.lyft.com" },
  { "name": "Delish", "url": "https://www.delish.com" },
  { "name": "Allrecipes", "url": "https://www.allrecipes.com" },
  { "name": "USPS", "url": "https://www.usps.com"},
  { "name": "MTA", "url": "https://www.mta.info" },
  { "name": "China EMS", "url": "https://www.ems.com.cn"},
  { "name": "Tripadvisor", "url": "https://www.tripadvisor.com"},
  { "name": "Expedia", "url": "https://www.expedia.com"},
  { "name": "长隆旅游", "url": "https://www.chimelong.com", "keyify_name": "chimelong" },
  { "name": "UHS", "url": "https://www.uhs.com" },
  { "name": "Delta Dental", "url": "https://www.deltadental.com", "keyify_name": "deltadental" },
  { "name": "Women's Health", "url": "https://www.womenshealthmag.com", "keyify_name": "womenshealth" },
  { "name": "Human Life International", "url": "https://www.hli.org" },
  { "name": "NY Dental", "url": "https://www.nydentalgroup.com", "keyify_name": "nydentalgroup" },
  { "name": "VSIGO(视客眼镜)", "url": "https://www.vsigo.cn", "keyify_name": "vsigo" },
  { "name": "暂停实验室", "url": "https://ebp.gesedna.com", "keyify_name": "ebpgesedna", "apptype": "msedge" },
  { "name": "Prevention", "url": "https://www.prevention.com" },
  { "name": "State Farm", "url": "https://www.statefarm.com", "apptype": "msedge" },
  { "name": "KFC", "url": "https://www.kfc.com" },
  { "name": "Subway", "url": "https://www.subway.com" },
  { "name": "McDonald's", "url": "https://www.mcdonalds.com", "keyify_name": "mcdonalds" },
  { "name": "Apple Store", "url": "https://www.apple.com/store", "keyify_name": "applestore", "icon": "apple.webp" },
  { "name": "Apple Retail Store", "url": "https://www.apple.com/retail", "keyify_name": "appleretail", "icon": "apple.webp" },
  { "name": "Samsung", "url": "https://www.samsung.com" },
  { "name": "Nordstrom", "url": "https://www.nordstrom.com" },
  { "name": "adidas", "url": "https://www.adidas.com" },
  { "name": "NexPhone", "url": "https://nexphone.com" },
  { "name": "Modani", "url": "https://modani.com" },
  { "name": "Wawa", "url": "https://www.wawa.com" },
  { "name": "Casey's", "url": "https://www.caseys.com", "apptype": "msedge", "keyify_name": "caseys" },
  { "name": "Moon Star", "url": "https://moonstarendicott.com", "keyify_name": "moonstarendicott" },
  { "name": "什么值得买", "url": "https://www.smzdm.com", "apptype": "msedge", "keyify_name": "smzdm" },
  { "name": "Roku", "url": "https://www.roku.com" },
  { "name": "KZ Audio", "url": "https://kz-audio.com" },
  { "name": "Instacart", "url": "https://www.instacart.com" },
  { "name": "Albertsons", "url": "https://www.albertsons.com" },
  { "name": "Etsy", "url": "https://www.etsy.com" },
  { "name": "InnoSearch AI", "url": "https://www.innosearch.ai", "keyify_name": "innosearch" },
  { "name": "Kmart", "url": "https://www.kmart.com" },
  { "name": "Foodpanda PH", "url": "https://www.foodpanda.ph" },
  { "name": "GrabFood", "url": "https://food.grab.com" },
  { "name": "Lenovo US", "url": "https://www.lenovo.com/us/en/", "keyify_name": "lenovo_us", "icon": "lenovo.webp" },
  { "name": "Lenovo China", "url": "https://www.lenovo.com.cn/", "keyify_name": "lenovo_cn", "icon": "lenovo.webp" },
  { "name": "In-N-Out", "url": "https://www.in-n-out.com", "keyify_name": "innout" },
  { "name": "Taco John's Order", "url": "https://order.tacojohns.com", "keyify_name": "tacojohns_order", "icon": "tacojohns.webp" },
  { "name": "Taco John's", "url": "https://www.tacojohns.com", "keyify_name": "tacojohns", "icon": "tacojohns.webp" },
  { "name": "Interstride", "url": "https://www.interstride.com" },
  { "name": "Burger King", "url": "https://www.bk.com", "keyify_name": "bk", "apptype": "msedge" },
  { "name": "Burger King China Careers", "url": "https://app.mokahr.com/social-recruitment/bkchina/164000#/home", "keyify_name": "bk_china_recruitment", "icon": "bk.webp" },
  { "name": "Made-in-China.com", "url": "https://www.made-in-china.com", "apptype": "msedge", "keyify_name": "madeinchina" },
  { "name": "GOG.com", "url": "https://www.gog.com", "keyify_name": "gog" },
  { "name": "Luckin Coffee", "url": "https://in.luckincoffee.com", "keyify_name": "luckin" },
  { "name": "Bosideng", "url": "https://www.bosidengfashion.com" },
  { "name": "Gmail", "url": "https://mail.google.com" },
  { "name": "Google Trends", "url": "https://trends.google.com" },
  { "name": "Google Blog", "url": "https://blog.google", "icon": "google.webp" },
  { "name": "Google Translate", "url": "https://translate.google.com" },
  { "name": "Chrome Web Store", "url": "https://chromewebstore.google.com" },
  { "name": "IRS", "url": "https://www.irs.gov" },
  { "name": "USCIS", "url": "https://www.uscis.gov" },
  { "name": "SSA", "url": "https://www.ssa.gov" },
  { "name": "TSA", "url": "https://www.tsa.gov" },
  { "name": "DOS", "url": "https://www.state.gov" },
  { "name": "USA.gov", "url": "https://www.usa.gov" },
  { "name": "IdentityTheft", "url": "https://www.identitytheft.gov" },
  { "name": "FTC", "url": "https://www.ftc.gov" },
  { "name": "FDA", "url": "https://www.fda.gov" },
  { "name": "FED", "url": "https://www.federalreserve.gov" },
  { "name": "DOL", "url": "https://www.dol.gov" },
  { "name": "DOD", "url": "https://www.defense.gov" },
  { "name": "GSA", "url": "https://www.gsa.gov" },
  { "name": "DHS", "url": "https://www.dhs.gov" },
  { "name": "DEA", "url": "https://www.dea.gov" },
  { "name": "EEOC", "url": "https://www.eeoc.gov" },
  { "name": "NSA", "url": "https://www.nsa.gov" },
  { "name": "DOJ", "url": "https://www.justice.gov" },
  { "name": "OMB", "url": "https://www.whitehouse.gov/omb" },
  { "name": "Freedom.gov", "url": "https://freedom.gov", "keyify_name": "freedomgov" },
  { "name": "NASA", "url": "https://www.nasa.gov" },
  { "name": "White House", "url": "https://www.whitehouse.gov", "keyify_name": "whitehouse" },
  { "name": "analytics.usa.gov", "url": "https://analytics.usa.gov", "keyify_name": "analyticsusagov", "apptype": "msedge" },
  { "name": "ID.me", "url": "https://id.me", "keyify_name": "idme" },
  { "name": "Free File", "url": "https://www.freefilefillableforms.com" },
  { "name": "CDC", "url": "https://www.cdc.gov" },
  { "name": "ChatGPT", "url": "https://chat.openai.com", "icon": "../pwa/chatgpt.webp" },
  { "name": "Gemini", "url": "https://gemini.google.com", "icon": "../pwa/gemini.webp" },
  { "name": "Arena AI", "url": "https://arena.ai" },

  { "name": "中国政府网", "url": "https://www.gov.cn", "keyify_name": "govcn" },
  { "name": "连云港住房公积金", "url": "https://12329.zfgjj.lyg.gov.cn", "keyify_name": "lygfund" },
  { "name": "AWS", "url": "https://aws.amazon.com" },
  { "name": "Google Cloud", "url": "https://cloud.google.com" },
  { "name": "Alibaba Cloud", "url": "https://www.alibabacloud.com", "icon": "aliyun.webp" },
  { "name": "阿里云中国", "url": "https://cn.aliyun.com", "keyify_name": "aliyun" },
  { "name": "Tencent Cloud", "url": "https://www.tencentcloud.com" },
  { "name": "腾讯云中国", "url": "https://cloud.tencent.com", "keyify_name": "tencentcloudcn", "icon": "tencentcloud.webp" },
  { "name": "Yandex Cloud", "url": "https://yandex.cloud" },

  { "name": "DocuSign", "url": "https://www.docusign.com", "apptype": "msedge" },
  { "name": "Richard Dawkins Foundation", "url": "https://richarddawkins.net" },
  { "name": "Defend Girls", "url": "https://www.defendgirls.com" },
  { "name": "Tonga Independent", "url": "https://tongaindependent.com" },
  { "name": "Mitchell Hashimoto", "url": "https://mitchellh.com", "keyify_name": "mitchellh" },
  { "name": "Sinya Lee", "url": "https://sinyalee.com/blog" },
  { "name": "Sinya Lee Blog", "url": "https://sinyalee.com/blog", "keyify_name": "sinyalee_blog", "icon": "sinyalee.webp" },
  { "name": "Jeffrey Snover's Blog", "url": "https://www.jsnover.com", "keyify_name": "jsnover" },
  { "name": "Ryan Marler's Blog", "url": "https://marler8997.github.io", "keyify_name": "marler8997_blog" },
  { "name": "The Electronic Intifada", "url": "https://electronicintifada.net", "keyify_name": "electronicintifada" },
  { "name": "South Florida Sun Sentinel", "url": "https://www.sun-sentinel.com", "keyify_name": "sunsentinel" },
  { "name": "Herb Sutter", "url": "https://herbsutter.com", "keyify_name": "herbsutter" },
  { "name": "Bjarne Stroustrup", "url": "https://www.stroustrup.com", "keyify_name": "bjarnestroustrup" },
  { "name": "GCC", "url": "https://gcc.gnu.org", "icon": "../native/gcc.webp" },
  { "name": "GCC MCF", "url": "https://gcc-mcf.lhmouse.com", "keyify_name": "gccmcf", "icon": "lhmouse.webp" },
  { "name": "ungoogled-chromium binaries", "url": "https://ungoogled-software.github.io/ungoogled-chromium-binaries/", "keyify_name": "ungoogled_chromium" },
  { "name": "Webull", "url": "https://www.webull.com" },
  { "name": "Bank of America", "url": "https://www.bankofamerica.com" },
  { "name": "Binance", "url": "https://www.binance.com" },
  { "name": "Barron's", "url": "https://www.barrons.com", "keyify_name": "barrons" },
  { "name": "StockCharts", "url": "https://stockcharts.com", "keyify_name": "stockcharts", "apptype": "msedge" },
  { "name": "Robinhood", "url": "https://robinhood.com" },
  { "name": "Capital.com", "url": "https://capital.com", "keyify_name": "capitalcom" },
  { "name": "Barchart", "url": "https://www.barchart.com" },
  { "name": "Exchange‑Rates.org", "url": "https://www.exchange-rates.org", "keyify_name": "exchangerates" },
  { "name": "Coinglass", "url": "https://www.coinglass.com" },
  { "name": "Coinglass Liquidations", "url": "https://www.coinglass.com/liquidations", "keyify_name": "coinglassliq", "icon": "coinglass.webp" },
  { "name": "AlphaSpread", "url": "https://www.alphaspread.com", "apptype": "msedge" },
  { "name": "Vanguard", "url": "https://investor.vanguard.com" },
  { "name": "Wise", "url": "https://wise.com" },
  { "name": "胡润百富", "url": "https://www.hurun.net", "keyify_name": "hurun" },
  { "name": "매일경제", "url": "https://www.mk.co.kr", "keyify_name": "mkcokr" },
  { "name": "Moneycontrol", "url": "https://www.moneycontrol.com" },
  { "name": "Free Software Foundations", "url": "https://www.fsf.org", "keyify_name": "fsf" },
  { "name": "librephone", "url": "https://librephone.fsf.org", "icon": "fsf.webp" },
  { "name": "SF Conservancy", "url": "https://sfconservancy.org/" },
  { "name": "RA2: Chrono Divide", "url": "https://game.chronodivide.com", "keyify_name": "chronodivide" },
  { "name": "WoW Token Prices", "url": "https://wowtoken.app", "keyify_name": "wowtoken" },
  { "name": "Video Game History Foundation", "url": "https://gamehistory.org", "keyify_name": "vghf" },
  { "name": "Wipefest", "url": "https://www.wipefest.gg" },
  { "name": "Floppy Bird", "url": "https://nebezb.com/floppybird" },
  { "name": "Eaglercraft", "url": "https://eaglercraft.com" },
  { "name": "D3Wasm Doom", "url": "https://wasm.continuation-labs.com/d3demo", "keyify_name": "d3wasm" },
  { "name": "DOOM Shareware", "url": "https://silentspacemarine.com" },
  { "name": "Geforce Now", "url": "https://play.geforcenow.com", "icon": "nvidia.webp" },
  { "name": "4399", "url": "https://www.4399.com" },
  { "name": "PizzINT", "url": "https://www.pizzint.watch" },
  { "name": "3Blue1Brown", "url": "https://www.3blue1brown.com" },
  { "name": "Neal.fun", "url": "https://neal.fun", "keyify_name": "nealfun" },
  { "name": "Mumu Emulator(模拟器)", "url": "https://mumu.163.com", "keyify_name": "mumu" },
  { "name": "MumuPlayer", "url": "https://www.mumuplayer.com", "keyify_name": "mumuplayer", "icon": "mumu.webp" },
  { "name": "Warcraft 3 Replays", "url": "https://war3replays.com", "keyify_name": "war3replays" },
  { "name": "刹车大师", "url": "https://breakbreak.app/", "keyify_name": "brake_master_game" },
  { "name": "3D Pinball", "url": "https://pinball.alula.me", "keyify_name": "pinballalulame" },
  { "name": "United Nations", "url": "https://www.un.org", "keyify_name": "un" },
  { "name": "International Competition Network", "url": "https://www.internationalcompetitionnetwork.org" },
  { "name": "Marie Claire", "url": "https://www.marieclaire.com" },
  { "name": "FULU", "url": "https://fulu.org" },
  { "name": "悦颜社", "url": "https://yueyanshe.com", "keyify_name": "yueyanshe" },
  { "name": "WWD", "url": "https://wwd.com" },
  { "name": "Harper's Bazaar", "url": "https://www.harpersbazaar.com", "keyify_name": "harpersbazaar" },
  { "name": "The List", "url": "https://www.thelist.com" },
  { "name": "AGE动漫", "url": "https://www.agedm.io", "apptype": "msedge", "keyify_name": "ageanimation" },
  { "name": "Linovelib", "url": "https://www.linovelib.com", "apptype": "msedge"  },
  { "name": "Bilinovel", "url": "https://www.bilinovel.com", "apptype": "msedge", "icon": "linovelib.webp" },
  { "name": "Lightnovel Kingdom", "url": "https://www.lightnovel.fun/cn" },
  { "name": "BrowserBench", "url": "https://browserbench.org" },
  { "name": "ClearWebStats", "url": "https://www.clearwebstats.com" },
  { "name": "China Firewall Test", "url": "https://www.chinafirewalltest.com" },
  { "name": "Counterpoint Research", "url": "https://counterpointresearch.com" },
  { "name": "OpenBenchmarking.org", "url": "https://openbenchmarking.org", "keyify_name": "openbenchmarking"},
  { "name": "Cloudflare Speed Test", "url": "https://speed.cloudflare.com", "keyify_name": "cloudflare" },
  { "name": "My Location", "url": "https://my-location.org" },
  { "name": "IDC", "url": "https://www.idc.com" },
  { "name": "Who.is", "url": "https://who.is", "keyify_name": "whois" },
  { "name": "MarineTraffic", "url": "https://www.marinetraffic.com" },
  { "name": "Flightradar24", "url": "https://www.flightradar24.com" },
  { "name": "FlightAware Live", "url": "https://www.flightaware.com/live", "icon": "flightaware.webp" },
  { "name": "Iran War Live", "url": "https://iran-war-live.com" },
  { "name": "UkraineWarLosses", "url": "https://ukrainewarlosses.org" },
  { "name": "OilPrice", "url": "https://oilprice.com" },
  { "name": "Finbold", "url": "https://finbold.com" },
  { "name": "FRED Economic Data", "url": "https://fred.stlouisfed.org", "keyify_name": "fred" },
  { "name": "NUKEMAP", "url": "https://nuclearsecrecy.com/nukemap" },
  { "name": "NY Times", "url": "https://www.nytimes.com" , "keyify_name": "nytimes"},
  { "name": "Netflix", "url": "https://www.netflix.com" },
  { "name": "Pixiv", "url": "https://www.pixiv.net" },
  { "name": "DramaBox", "url": "https://www.dramaboxapp.com" },
  { "name": "yinghuafabu⚠️💣", "url": "https://www.yinghuafabu.com", "keyify_name": "yinghuafabu" },
  { "name": "yinghuadongmanorg", "url": "https://yinghuadongman.org.cn" },
  { "name": "vyhhua⚠️💣", "url": "https://v.yhhua.com.cn", "keyify_name": "vyhhua" },
  { "name": "GYING (观影)", "url": "https://www.gying.si", "keyify_name": "gying" },
  { "name": "AFV", "url": "https://www.afv.com" },
  { "name": "Daily Mail", "url": "https://www.dailymail.co.uk" },
  { "name": "LeetCode (CN)", "url": "https://leetcode.cn", "keyify_name": "leetcodecn", "icon": "leetcode.webp"},
  { "name": "ISO C++", "url": "https://isocpp.org" , "keyify_name": "isocpp"},
  { "name": "Java", "url": "https://www.java.com" },
  { "name": "V lang", "url": "https://vlang.io" },
  { "name": "WeChat Read", "url": "https://weread.qq.com" , "keyify_name": "wechatread"},
  { "name": "Qingting FM", "url": "https://www.qtfm.cn" , "keyify_name": "qingtingfm"},
  { "name": "Ximalaya", "url": "https://www.ximalaya.com" },
  { "name": "NVIDIA", "url": "https://www.nvidia.com" },
  { "name": "阮一峰", "url": "https://www.ruanyifeng.com", "keyify_name": "ruanyifeng" },
  { "name": "Veritasium", "url": "https://www.veritasium.com" },
  { "name": "The Lunduke Journal", "url": "https://lunduke.com" },

  { "name": "MGTOW.TV", "url": "https://www.mgtow.tv" },
  { "name": "Incels.is", "url": "https://incels.is", "keyify_name": "incels" },
  { "name": "Better Bachelor", "url": "https://betterbachelor.locals.com" },
  { "name": "The33Secrets", "url": "https://www.the33secrets.com"},
  { "name": "ToddV Dating", "url": "https://toddvdating.com" },

  { "name": "CurseForge", "url": "https://www.curseforge.com" },
  { "name": "MineCraft Forum", "url": "https://www.minecraftforum.net", "keyify_name": "minecraftforum" },
  { "name": "IGN", "url": "https://www.ign.com" },
  { "name": "Wowhead", "url": "https://www.wowhead.com" },
  { "name": "NGA", "url": "https://bbs.nga.cn", "keyify_name": "ngacn" },
  { "name": "Team Liquid", "url": "https://teamliquid.com" },
  { "name": "Steam Community", "url": "https://steamcommunity.com" },
  { "name": "Warcraft Tavern", "url": "https://www.warcrafttavern.com" },
  { "name": "Investing", "url": "https://www.investing.com" },
  { "name": "网易DD", "url": "https://dd.163.com/room/100100", "apptype": "msedge", "keyify_name": "neteasedd" },
  { "name": "ResetEra", "url": "https://www.resetera.com" },
  { "name": "ProtonDB", "url": "https://www.protondb.com" },
  { "name": "TradingView", "url": "https://www.tradingview.com", "apptype": "msedge" },
  { "name": "Capital One", "url": "https://verified.capitalone.com", "apptype": "msedge" },
  { "name": "8marketcap", "url": "https://8marketcap.com", "apptype": "msedge", "keyify_name": "eightmarketcap" },
  { "name": "Paypal", "url": "https://www.paypal.com" },
  { "name": "Moomoo", "url": "https://www.moomoo.com" },
  { "name": "TheStreet", "url": "https://www.thestreet.com" },
  { "name": "MarketWatch", "url": "https://www.marketwatch.com" },
  { "name": "24/7 Wall St.", "url": "https://247wallst.com", "keyify_name": "247wallst" },
  { "name": "WebAssembly", "url": "https://webassembly.org" },
  { "name": "WebAssembly Opcodes", "url": "https://wasm-chart.pengowray.com", "keyify_name": "wasm_chart", "icon": "webassembly.webp" },
  { "name": "GeeksForGeeks", "url": "https://www.geeksforgeeks.org" },
  { "name": "Aurora Store", "url": "https://store.auroraoss.com", "keyify_name":"aurorastore" },
  { "name": "WeChat Devs", "url": "https://developers.weixin.qq.com", "keyify_name": "wechatdevelopers"},
  { "name": "DontKillMyApp", "url": "https://dontkillmyapp.com" },
  { "name": "Microsoft Clarity" , "url": "https://clarity.microsoft.com" },
  { "name": "LearnCpp", "url": "https://www.learncpp.com" },
  { "name": "SlingAcademy", "url": "https://www.slingacademy.com" },
  { "name": "Linux.toys", "url": "https://linux.toys", "keyify_name": "linuxtoys" },
  { "name": "Neocities", "url": "https://neocities.org" },
  { "name": "AgentSkills", "url": "https://agentskills.io" },
  { "name": "LibHunt", "url": "https://www.libhunt.com"},
  { "name": "ModelScope", "url": "https://modelscope.cn" },
  { "name": "Public Apis", "url": "https://publicapis.io" },
  { "name": "GitHub Status", "url": "https://www.githubstatus.com" },
  { "name": "UseBottles", "url": "https://usebottles.com" },
  { "name": "Moka", "url": "https://app.mokahr.com", "apptype": "msedge" },
  { "name": "Keep Android Open", "url": "https://keepandroidopen.org" },
  { "name": "JSBin", "url": "https://jsbin.com" },
  { "name": "DEV Community", "url": "https://dev.to", "keyify_name": "devto" },
  { "name": "Can I Use", "url": "https://caniuse.com" },
  { "name": "WPS", "url": "https://www.wps.com/wpsdocs" },
  { "name": "WPS (CN)", "url": "https://www.kdocs.cn", "keyify_name":"wpscn", "icon":"wps.webp" },
  { "name": "NOAI DDG", "url": "https://noai.duckduckgo.com", "keyify_name": "noaiduckduckgo", "icon": "../pwa/duckduckgo.webp" },
  { "name": "Downdetector", "url": "https://downdetector.com" },
  { "name": "Startpage", "url": "https://www.startpage.com", "apptype": "msedge" },
  { "name": "Brave Search", "url": "https://search.brave.com", "apptype": "msedge" },
  { "name": "Kagi", "url": "https://kagi.com" },
  { "name": "Mojeek", "url": "https://www.mojeek.com" },
  { "name": "SearXNG", "url": "https://docs.searxng.org" },
  { "name": "searx.space", "url": "https://searx.space", "keyify_name": "searx_space", "icon": "searxng.webp" },
  { "name": "China Unicom Shanghai E-Bill", "url": "https://ebill.10010sh.cn", "keyify_name": "unicom_sh_ebill", "icon": "../wechatmini/chinaunicom.webp" },
  { "name": "DingTalk", "url": "https://workspace.dingtalk.com" },
  { "name": "QQ Mail", "url": "https://mail.qq.com", "keyify_name":"qqmail" },
  { "name": "163 Mail", "url": "https://mail.163.com", "keyify_name":"netease163" },
  { "name": "126 Mail", "url": "https://mail.126.com", "keyify_name":"netease126" },
  { "name": "yeah.net Mail", "url": "https://mail.yeah.net", "keyify_name":"yeahnet" },
  { "name": "Auction.com", "url": "https://www.auction.com", "keyify_name": "auctioncom" },
  { "name": "WeWork", "url": "https://www.wework.com", "apptype": "msedge"},
  { "name": "Airbnb", "url": "https://www.airbnb.com" },
  { "name": "Booking", "url": "https://www.booking.com" },
  { "name": "CarNewsChina", "url": "https://carnewschina.com" },
  { "name": "CleanTechnica", "url": "https://cleantechnica.com" },
  { "name": "The Drive", "url": "https://www.thedrive.com" },
  { "name": "驾考宝典", "url": "https://www.jiakaobaodian.com", "keyify_name": "jiakaobaodian" },
  { "name": "mobile.de", "url": "https://www.mobile.de", "keyify_name": "mobilede" },
  { "name": "Driving Practice Tests", "url": "https://drivingpracticetests.com", "keyify_name": "driving_practice_tests", "apptype": "msedge" },
  { "name": "Carscoops", "url": "https://www.carscoops.com" },
  { "name": "Ticketmaster", "url": "https://www.ticketmaster.com" },
  { "name": "Ctrip", "url": "https://www.ctrip.com" },
  { "name": "Tao Piao Piao", "url": "https://www.taopiaopiao.com", "keyify_name":"taopiaopiao" },
  { "name": "CodeSignal", "url": "https://codesignal.com" },
  { "name": "Remote OK", "url": "https://remoteok.com", "keyify_name": "remoteok" },
  { "name": "Layoffs.fyi", "url": "https://layoffs.fyi", "keyify_name": "layoffsfyi" },
  { "name": "ADP", "url": "https://www.adp.com", "keyify_name": "adp", "apptype": "msedge" },
  { "name": "Taco John's Careers", "url": "https://careers.tacojohns.com", "keyify_name": "tacojohns_careers", "icon": "tacojohns.webp" },
  { "name": "11000.online", "url": "https://www.11000.online", "keyify_name": "onethousandonline", "apptype": "msedge" },
  { "name": "Chinese Text Project", "url": "https://ctext.org", "keyify_name": "ctext", "apptype": "msedge" },
  { "name": "Eudic", "url": "https://dict.eudic.net" },
  { "name": "劝学", "url": "https://www.quanxue.cn", "keyify_name": "quanxue" },
  { "name": "新东方", "url": "https://www.xdf.cn", "keyify_name": "xdf" },
  { "name": "Chegg", "url": "https://www.chegg.com" },
  { "name": "名库文学", "url": "https://www.mingku.cc", "keyify_name": "mingku" },
  { "name": "书斋阁", "url": "https://www.shuzhaige.com", "keyify_name": "shuzhaige" },
  { "name": "一起读历史", "url": "https://www.dulishi.cn", "keyify_name": "dulishi" },
  { "name": "超星V8", "url": "https://v8.chaoxing.com", "keyify_name": "chaoxingv8" },
  { "name": "超星iMooc", "url": "https://imooc.ntu.edu.cn", "keyify_name": "ntuimooc", "icon": "chaoxingv8.webp" },
  { "name": "红警DIY", "url": "https://bbs.ra2diy.com", "keyify_name": "ra2diy" },
  { "name": "OSDev Forum", "url": "https://forum.osdev.org", "keyify_name": "osdevforum", "icon": "osdevorg.webp" },
  { "name": "WoW.tools Archive", "url": "https://archive.wow.tools", "keyify_name": "wowtoolsarchive", "apptype": "msedge" },
  { "name": "Liquipedia", "url": "https://liquipedia.net", "apptype": "msedge" },
  { "name": "Marxists Internet Archive", "url": "https://www.marxists.org", "keyify_name": "marxistsorg" },
  { "name": "OSDev.org" , "url": "https://wiki.osdev.org", "keyify_name": "osdevorg" },
  { "name": "Consumer Rights Wiki", "url": "https://consumerrights.wiki" },
  { "name": "Anime Wiki", "url": "https://anibase.net" },
  { "name": "Wikisource", "url": "https://en.wikisource.org" },
  { "name": "Wikiwand", "url": "https://www.wikiwand.com" },
  { "name": "wikiHow", "url": "https://www.wikihow.com", "apptype": "msedge" },
  { "name": "RepRap", "url": "https://reprap.org" },
  { "name": "PopulationPyramid.net", "url": "https://www.populationpyramid.net", "keyify_name": "poppyramidnet" },
  { "name": "PopulationPyramids.org", "url": "https://www.populationpyramids.org", "keyify_name": "poppyramidsorg" },
  { "name": "Repair Wiki", "url": "https://repair.wiki" },
  { "name": "Wikimedia Commons", "url": "https://commons.wikimedia.org/wiki/Main_Page", "keyify_name": "wikimedia_commons", "apptype": "msedge" },
  { "name": "seeklogo", "url": "https://seeklogo.com" },
  { "name": "Warcraft Wiki", "url": "https://warcraft.wiki.gg", "keyify_name": "warcraft_wiki" },
  { "name": "REVCOM.US", "url": "https://revcom.us/en", "keyify_name": "revcomus" },
  { "name": "YouVersion Bible", "url": "https://bible.com", "keyify_name": "biblecom" },
  { "name": "Veducation", "url": "https://www.veducation.world" },
  { "name": "万有真源", "url": "https://www.wanyouzhenyuan.cn", "keyify_name": "wanyouzhenyuan" },
  { "name": "Reuters", "url": "https://www.reuters.com" },
  { "name": "Washington Post", "url": "https://www.washingtonpost.com" },
  { "name": "CNN", "url": "https://www.cnn.com" },
  { "name": "Fox News", "url": "https://www.foxnews.com" },
  { "name": "USA Today", "url": "https://www.usatoday.com" },
  { "name": "Al Jazeera", "url": "https://www.aljazeera.com" },
  { "name": "Foreign Policy", "url": "https://foreignpolicy.com" },
  { "name": "The Telegraph", "url": "https://www.telegraph.co.uk" },
  { "name": "CGTN", "url": "https://www.cgtn.com" },
  { "name": "Fortune", "url": "https://fortune.com" },
  { "name": "FactCheck.org", "url": "https://www.factcheck.org", "apptype": "msedge", "keyify_name": "factcheck" },
  { "name": "Scientific American", "url": "https://www.scientificamerican.com" },
  { "name": "Popular Mechanics" , "url": "https://www.popularmechanics.com" },
  { "name": "Canva", "url": "https://www.canva.com"},
  { "name": "Figma", "url": "https://www.figma.com", "apptype": "msedge" },
  { "name": "Subtitle Tools", "url": "https://subtitletools.com"},
  { "name": "Sacramento Bee", "url": "https://www.sacbee.com"},
  { "name": "POLITICO", "url": "https://www.politico.com"},
  { "name": "The Daily Signal", "url": "https://www.dailysignal.com", "keyify_name": "dailysignal" },
  { "name": "FreightWaves", "url": "https://www.freightwaves.com" },
  { "name": "ADWEEK", "url": "https://www.adweek.com" },
  { "name": "HuffPost", "url": "https://www.huffpost.com" },
  { "name": "Miami Herald", "url": "https://www.miamiherald.com" },
  { "name": "Financial Times", "url": "https://www.ft.com" },
  { "name": "Delaware Online", "url": "https://www.delawareonline.com" },
  { "name": "Scripps News", "url": "https://www.scrippsnews.com" },
  { "name": "San Francisco Chronicle", "url": "https://www.sfchronicle.com", "keyify_name": "sfchronicle" },
  { "name": "Archyde", "url": "https://www.archyde.com" },
  { "name": "Democracy Now!", "url": "https://www.democracynow.org", "keyify_name": "democracynow" },
  { "name": "Salon", "url": "https://www.salon.com", "apptype": "msedge" },
  { "name": "NPR", "url": "https://www.npr.org", "apptype": "msedge" },
  { "name": "Futurity", "url": "https://www.futurity.org" },
  { "name": "People", "url": "https://people.com" },
  { "name": "Hello Partner", "url": "https://hellopartner.com" },
  { "name": "C-SPAN", "url": "https://www.c-span.org", "keyify_name": "cspan" },
  { "name": "ICIJ", "url": "https://www.icij.org" },
  { "name": "The Atlantic", "url": "https://www.theatlantic.com" },
  { "name": "联合早报", "url": "https://www.zaobao.com.sg", "keyify_name": "zaobao" },
  { "name": "Pluralistic", "url": "https://pluralistic.net" },
  { "name": "Michael Hudson", "url": "https://michael-hudson.com" },
  { "name": "Judge Nap", "url": "https://judgenap.com" },
  { "name": "Chris Williamson", "url": "https://chriswillx.com", "keyify_name": "chriswillx" },
  { "name": "Donald J. Trump", "url": "https://www.donaldjtrump.com", "keyify_name": "donaldjtrump" },
  { "name": "WinRed", "url": "https://winred.com" },
  { "name": "Harldan's Guides", "url": "https://www.harldan.com", "keyify_name": "harldan" },
  { "name": "Jody Bruchon", "url": "https://www.jodybruchon.com" },
  { "name": "AI Focus", "url": "https://aifoc.us" },
  { "name": "0xSid", "url": "https://www.0xsid.com" },
  { "name": "Stallman", "url": "https://stallman.org" },
  { "name": "Tyler Raw", "url": "https://tylerraw.com", "apptype": "msedge" },
  { "name": "AMD", "url": "https://www.amd.com" },


  { "name": "Radio Television of Afghanistan", "url": "https://rta.af", "keyify_name": "rtaaf"},
  { "name": "求是", "url": "https://www.qstheory.cn", "keyify_name": "qstheory"},
  { "name": "حزب کمونیست ایران مارکسیست لنینیست مائوئیست", "url": "https://cpimlm.org", "apptype": "msedge", "keyify_name": "cpimlm"},
  { "name": "Geopolitical Economy Report", "url": "https://geopoliticaleconomy.com", "keyify_name": "geopoliticaleconomy" },
  { "name": "World Affairs In Context", "url": "https://www.worldaffairsincontext.com" },
  { "name": "Democracy at Work", "url": "https://www.democracyatwork.info" },
  { "name": "ProPublica", "url": "https://www.propublica.org" },
  { "name": "Bar & Bench", "url": "https://www.barandbench.com", "keyify_name": "barbench" },
  { "name": "MPR News", "url": "https://www.mprnews.org" },
  { "name": "Xinhua English", "url": "https://english.news.cn", "icon": "xinhuanews.webp" },
  { "name": "The Fluctus", "url": "https://www.thefluctus.com" },
  { "name": "Law & Crime", "url": "https://lawandcrime.com", "keyify_name": "lawandcrime" },
  { "name": "LiveScience", "url": "https://www.livescience.com" },
  { "name": "WBKO", "url": "https://www.wbko.com" },
  { "name": "Western Journal", "url": "https://www.westernjournal.com" },
  { "name": "Mediaite", "url": "https://www.mediaite.com" },
  { "name": "Surprising Ethics", "url": "https://surprisingethics.buzzsprout.com", "apptype": "msedge" },
  { "name": "MySPA!", "url": "https://myspa.nikkan-spa.jp", "keyify_name": "myspa" },
  { "name": "Joshi-SPA!", "url": "https://joshi-spa.jp", "keyify_name": "joshispa" },

  { "name": "Everyday (Sodexo)", "url": "https://everyday.dynamify.com", "keyify_name": "everyday_dynamify" },
  { "name": "Sporting News", "url": "https://www.sportingnews.com" },
  { "name": "Sports Illustrated", "url": "https://www.si.com", "keyify_name": "si" },
  { "name": "The Spun", "url": "https://thespun.com" },
  { "name": "HotCRP", "url": "https://hotcrp.com" },
  { "name": "ACM", "url": "https://www.acm.org" },
  { "name": "Oxford Academic", "url": "https://academic.oup.com", "apptype": "msedge", "keyify_name": "oupacademic", "icon": "oup.webp" },
  { "name": "ORCID", "url": "https://orcid.org" },
  { "name": "NCBI", "url": "https://www.ncbi.nlm.nih.gov" },
  { "name": "问卷星", "url": "https://www.wjx.cn", "keyify_name": "wenjuanxing" },

  { "name" : "Caltech", "url": "https://www.caltech.edu", "apptype": "msedge" },
  { "name" : "UChicago", "url": "https://www.uchicago.edu", "apptype": "msedge" },
  { "name" : "University of Oxford", "url": "https://www.ox.ac.uk", "keyify_name": "oxford", "apptype": "msedge" },
  { "name" : "Cornell University", "url": "https://www.cornell.edu", "keyify_name": "cornell", "apptype": "msedge" },
  { "name" : "Binghamton Univeristy", "url": "https://www.binghamton.edu", "keyify_name": "binghamton_edu"},
  { "name" : "Fudan University", "url": "https://www.fudan.edu.cn", "keyify_name": "fudan" },
  { "name" : "Harvard University", "url": "https://www.harvard.edu", "keyify_name": "harvard" },
  { "name" : "Stanford University", "url": "https://www.stanford.edu", "keyify_name": "stanford" },
  { "name" : "University of California, Berkeley", "url": "https://www.berkeley.edu", "keyify_name": "berkeley" },
  { "name" : "Columbia University", "url": "https://www.columbia.edu", "keyify_name": "columbia" },
  { "name" : "University of Michigan", "url": "https://umich.edu", "keyify_name": "umich" },
  { "name" : "University of Pennsylvania", "url": "https://www.upenn.edu", "keyify_name": "upenn" },
  { "name" : "Johns Hopkins University", "url": "https://www.jhu.edu", "keyify_name": "jhu", "apptype": "msedge" },
  { "name" : "Yale E360", "url": "https://e360.yale.edu" },
  { "name" : "University of Cambridge", "url": "https://www.cam.ac.uk", "keyify_name": "cambridge" },
  { "name" : "National University of Singapore (NUS)", "url": "https://nus.edu.sg", "keyify_name": "nus" },
  { "name" : "University of Tokyo (東京大学)", "url": "https://www.u-tokyo.ac.jp", "keyify_name": "utokyo" },
  { "name" : "Tsinghua University (清华大学)", "url": "https://www.tsinghua.edu.cn", "keyify_name": "tsinghua" },
  { "name" : "Peking University (北京大学)", "url": "https://www.pku.edu.cn", "keyify_name": "peking" },
  { "name" : "Shanghai Jiao Tong University (上海交通大学)", "url": "https://www.sjtu.edu.cn", "keyify_name": "sjtu" },
  { "name" : "Zhejiang University (浙江大学)", "url": "https://www.zju.edu.cn", "keyify_name": "zju" },
  { "name" : "Nanjing University (南京大学)", "url": "https://www.nju.edu.cn", "keyify_name": "nju" },

  { "name" : "hao123", "url": "https://www.hao123.com" },
  { "name" : "265上网导航", "url": "https://www.265.com", "keyify_name": "webportal265" },

  { "name" : "Yande", "url": "https://yande.re" },
  { "name" : "MissAV TV", "url": "https://missavtv.com/en" },
  { "name" : "JavHDPorn", "url": "https://www4.javhdporn.net" },
  { "name" : "Supjav", "url": "https://supjav.com" },
  { "name" : "avdanyuwiki", "url": "https://avdanyuwiki.com" },
  { "name" : "LuxureTV", "url": "https://en.luxuretv.com" },
  { "name" : "Beeg", "url": "https://beeg.com" },
  { "name" : "Hentaiplay", "url": "https://hentaiplay.net" },
  { "name" : "HentaiLA", "url": "https://hentaila.com" },
  { "name" : "t66y", "url": "https://www.t66y.com" },

  { "name" : "iCloud", "url": "https://www.icloud.com", "keyify_name": "icloud", "apptype": "msedge" },
  { "name" : "Live Science", "url": "https://www.livescience.com", "keyify_name": "livescience", "apptype": "msedge" },
  { "name" : "swissinfo", "url": "https://www.swissinfo.ch", "keyify_name": "swissinfo", "apptype": "msedge" },
  { "name" : "GoFundMe", "url": "https://www.gofundme.com", "keyify_name": "gofundme", "apptype": "msedge" },
  { "name" : "WBTV", "url": "https://www.wbtv.com", "keyify_name": "wbtv", "apptype": "msedge" },
  { "name" : "Novaya Gazeta Europe", "url": "https://novayagazeta.eu", "keyify_name": "novayagazeta", "apptype": "msedge" },
  { "name" : "Eyerys", "url": "https://www.eyerys.com" },
  { "name" : "The Straits Times", "url": "https://www.straitstimes.com", "keyify_name": "straitstimes" },
  { "name": "Parliamentlive.tv", "url": "https://parliamentlive.tv", "keyify_name": "parliamentlive" },
  { "name": "SRN News", "url": "https://srnnews.com" },
  { "name": "Bluewin", "url": "https://www.bluewin.ch" },
  { "name": "Desmos Calculator", "url": "https://www.desmos.com/calculator", "keyify_name": "desmos" },

  { "name": "Speaking of China", "url": "https://www.speakingofchina.com", "keyify_name": "speakingofchina", "apptype": "msedge" },

#  { "name" : "Proxy SwitchyOmega (V3)", "url": "extension://fnbemgdobbciiofjfaoaajboakejkdbo/options.html", "keyify_name": "proxyswitchyomegav3" , "apptype": "extension" },
]


# 🔠 Normalize name: lowercase and remove periods
def keyify(name):
    return name.lower().replace(".", "").replace(" ", "")

# 🧩 Templates
CONFIG_JS = """window.appConfig = {{
  title: "{title}",
  url: "{url}"
}};
"""

INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="manifest" href="manifest.json" />
  <link rel="stylesheet" href="styles.css" />
  <link rel="icon" href="icons/icon.webp" type="image/webp">
  <link rel="canonical" href="https://pwa-store-7x5.pages.dev/store/" />

  <script src="config.js"></script>
  <script src="sw-register.js"></script>
  <script src="install-check.js"></script>
</head>
<body>
  <h1>{title}</h1>
  <p id="status">Checking app status...</p>
  <button id="install">Install App</button>
    <div>
        URL of this website (you may need to copy it manually into your browser if the browser interface doesn’t allow you to open it directly): 
        <a href="#" id="self-link" target="_blank" rel="noopener"></a>
    </div>
    <div>
        Jump to: 
        <a href="#" id="jump-link" target="_blank" rel="noopener"></a>
    </div>
  <script src="detectssa.js"></script>
</body>
</html>
"""

def encode(text):
    return text.encode("utf-8")

def build_manifest(name, key, apptype="wrapper"):
    base = CATEGORIES_DIRS[apptype]
    manifest = {
        "id": f"./",
        "name": name,
        "short_name": name,
        "start_url": f"./?source=pwa",
        "scope": f"./",
        "background_color": "black",
        "theme_color": "black",
        "description": f"PWA Wrapper for {name}",
        "display": "standalone",
        "display_override": ["window-controls-overlay"],
        "icons": [{
            "src": f"./icons/icon.webp",
            "type": "image/webp",
            "sizes": "512x512"
        }]
    }
    return json.dumps(manifest, indent=2).encode("utf-8")

# 🚮 Clean existing outputs
for outdir in [OUTPUT_DIRS["wrapper"], OUTPUT_DIRS["extension"], OUTPUT_DIRS["msedge"]]:
    if outdir.exists():
        shutil.rmtree(outdir)

icons_found_count = 0
icons_not_found_count = 0

# 🛠️ Generation loop
for wrapper in WRAPPERS:
    name = wrapper["name"]
    apptype = wrapper.get("apptype", "wrapper")  # default to wrapper
    base_output = OUTPUT_DIRS[apptype]
    icons_dir = ICONS_DIRS[apptype]

    # Enforce keyify_name
    key = wrapper.get("keyify_name", keyify(name))
    wrapper["keyify_name"] = key

    url = wrapper["url"]
    icon_file = wrapper.get("icon", f"{key}.webp")

    dest = base_output / key
    icons_dest = dest / "icons"
    icons_dest.mkdir(parents=True, exist_ok=True)

    # Copy shared files
    for item in SHARED_DIR.iterdir():
        target = dest / item.name
        if item.is_file():
            shutil.copy(item, target)
        elif item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)

    # Copy icon
    icon_src = icons_dir / icon_file
    icon_dst = icons_dest / "icon.webp"
    if icon_src.exists():
        shutil.copy(icon_src, icon_dst)
        icons_found_count = icons_found_count + 1
    else:
        print(f"⚠️ Warning: icon not found → {icon_file} for {apptype}: {name}")
        icons_not_found_count = icons_not_found_count + 1

    # Generate config.js
    with open(dest / "config.js", "wb") as f:
        f.write(encode(CONFIG_JS.format(title=name, url=url, key=key)))

    # Generate index.html
    with open(dest / "index.html", "wb") as f:
        f.write(encode(INDEX_HTML.format(title=name)))

    # Generate manifest.json
    with open(dest / "manifest.json", "wb") as f:
        f.write(build_manifest(name, key, apptype))

    print(f"✅ Generated {apptype}: {name} → {key} → icon: {icon_file}")

print(f"icons_not_found_count:{icons_not_found_count}\ntotal_count:{icons_found_count+icons_not_found_count}")
