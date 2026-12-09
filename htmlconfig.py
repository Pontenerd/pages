#!/usr/bin/python3
# welcome to htmlconfig.py!

# change lines between """ to edit
# constant variables should be names clearly in ALL CAPS
# with the exception of TOP, it's suggested to keep a tab (4 spaces in python3) in front of each line

ROOT = "/home/olivewalters/Projects/pages"

RSS_IN = "content/feed.toml"
RSS_OUT = "public/feed.xml"

TOP = """
<!DOCTYPE html>
<html lang="en">
"""

HEADERS = """
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="preload" href="https://cdn.jsdelivr.net/npm/@xz/fonts@1/serve/cascadia-code.min.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@xz/fonts@1/serve/cascadia-code.min.css"></noscript>
    <meta name="description" content="personal website for olive">
    <meta property="og:title" content="olive"/>
    <meta name="fediverse:creator" content="@fern@pounced-on.me"/>
    <title>Olive's gay website</title>
    <link rel="stylesheet" href="/style.css"/>
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=B612:ital,wght@0,400;0,700;1,400;1,700&display=swap" rel="stylesheet">
"""

TOPBAR = """
    <div id="nav">
      <a href="/" class="blue spacedLink">home</a>
      <span>/</span>
      <a href="/projects" class="darkgreen spacedLink">projects</a>
      <span>/</span>
      <a href="/gallery" class="green spacedLink">gallery</a>
      <span>/</span>
      <a href="/blog" class="darkgreen spacedLink">blog</a>
      <span>/</span>
      <a href="/contact me" class="green spacedLink">contact</a>
            <span>/</span>
      <a href="/meta" class="green spacedLink">about</a>
      
    </div>
"""

FOOTER = """
    <div id="foot" class="monospaced">
        <div>
            oliveisa.dog 🏳️‍⚧️🏳️‍🌈 <br>
            <a class="coverLink" href="mailto:olive@oliveisa.dog">send me an email!</a>
            </div>
            <div>
             <a href="https://github.com/Pontenerd/pages"> source code for the website!</a><br>
        </div>

        

        <div>
            other<br>
            <a href="/feed.xml">rss feed</a><br>
        </div>
        <div>
            <a href=https://frogofthemonth.carrd.co aria-label="frog of the month">
            <img src=https://i.imgur.com/FoJSh5v.gif alt="frog of the month button" loading=lazy width=126 height=92>
            </a>
            <a href=https://foxbot.gay><img src=https://foxbot.gay/buttons/foxbot.gif alt="foxbot.gay button/></a>
            <img src=/assets/8831-estrogen.gif alt="powered by estrogen" loading=lazy width=88 height=31>
            </a>
        </div>
        </div>
"""
RSS_PAGE_END = ""
RSS_PAGE_HEADING = ""
# RSS_PAGE_HEADING = """<?xml version="1.0" encoding="UTF-8"?>
# <?xml-stylesheet href="https://roseis.gay/feed.xsl" type="text/xsl"?>
# <rss version="2.0">

# <channel>
#     <title>rose / bellatrix</title>
#     <link>https://roseis.gay/feed.xml</link>
#     <language>en-gb</language>
#     <copyright>rose / bellatrix &#xa9; 2025</copyright>
#     <description>rss feed for roseis.gay</description>
#     <atom:link xmlns:atom="http://www.w3.org/2005/Atom" href="https://roseis.gay/feed.xml" rel="self" type="application/rss+xml"/>
#     """

# RSS_PAGE_END = """
# </channel>
# </rss>
# """
