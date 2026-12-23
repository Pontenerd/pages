# !/usr/bin/python3
from sys import argv, exit
from pathlib import Path
from re import compile
from tomllib import load
from markdown import markdown
import htmlconfig

HELP_MESSAGE = """
python htmldown.py <OPTIONAL arguments>
    -v               : verbose, includes [DEBUG] infomation
    -r <root path>   : uses stated root path for output instead of 'htmlconfig.py'
    --exclude-extra  : DOES NOT add a navigation 'TOPBAR' or 'FOOTER' to <body> in final output
    --exclude-head   : DOES NOT add 'HEADERS' into <head> defined in final output
    -R               : DOES NOT generate RSS file from content/feed.toml to public/feed.xml
requires htmlconfig.py 'TOP' variable, and unless excluded, 'HEADERS', 'TOPBAR' and 'FOOTER'
requires markdown, 'pip install markdown'
scans for all '.md' files in subdirectory 'content'. reads 'path' from yaml frontmatter for
output path relative to root.
"""

DEBUG = False
RSS = True
EXCLUDE_EXTRA = False
EXCLUDE_HEAD = False
MARKDOWN_EXTENTIONS = ['extra', 'toc']
root = ""
# argument definitions
argvars = argv[0:]
# infile = argvars[0]
# if infile == "README.md":
#     exit(0)
if "-v" in argvars:
    DEBUG = True
if "--exclude-extra" in argvars:
    EXCLUDE_EXTRA = True
    if DEBUG:
        print("[DEBUG] EXCLUDE_EXTRA = True")
if "--exclude-head" in argvars:
    EXCLUDE_HEAD = True
    if DEBUG:
        print("[DEBUG] EXCLUDE_HEAD = True")
if "-r" in argvars:
    root = argvars[argvars.index("-r")+1]
if "-R" in argvars:
    RSS = False
if "-h" in argvars or "--help" in argvars or "-help" in argvars:
    print(HELP_MESSAGE)
    exit(0)


def xmlify(title: str, link: str, guid:str, description: str, date:str) -> str:
    return f"""
    <item>
        <title>{title}</title>
        <description>
            {description}
        </description>
        <link>{link}</link>
        <guid>{guid}</guid>
        <pubDate>{date}</pubDate>
    </item>
    """


def makexmlfile(rss_input:Path, rss_output:Path):
    with open(rss_input, "rb") as f:
        toml = load(f)

    page_body = ""
    for item in toml['item']:
        title = item.get('title')
        link = item.get('link')
        guid = item.get('guid')
        description = item.get('description')
        date = item.get('pubDate')
        page_body += xmlify(title, link, guid, description, date)

    with open(rss_output, "w") as f:
        f.write(htmlconfig.RSS_PAGE_HEADING + page_body + htmlconfig.RSS_PAGE_END)
        print(f"[RSSF]: output at '{rss_output}'")


def addHashMarkToHTML(htmlstring: str) -> str:
    """return htmlstring but with decorative element
    added infront of the first instance of heading 1"""
    if match := compile("<h1.*?>").search(htmlstring): # checks if there is a match
        h1start, h1end = match.span()
        HASHMARKSTRING = '<h1 class="title"><span class="hash">#</span>'
        (htmlstring) = (
            htmlstring[:h1start] +
            HASHMARKSTRING +
            htmlstring[h1end:])
        return htmlstring
    else: # where no regex match in string
        if DEBUG:
            print(f"[DEBUG]: regex <h1.*?> could not be matched in page")
        return htmlstring


def createPageString(contentstring: str) -> str:
    """return string of html file with parameters in 'htmlconfig.py',
    with content defined in an input string in html format"""
    header = ""
    topbar = ""
    footer = ""
    if not EXCLUDE_HEAD:
        header = htmlconfig.HEADERS
    if not EXCLUDE_EXTRA:
        topbar = htmlconfig.TOPBAR
        footer = htmlconfig.FOOTER
    return f"""
{htmlconfig.TOP}
<head>
{header}
</head>

<body>
{topbar}
<div class="contentWrap">
{contentstring}
</div>
{footer}
</body>
</html>
"""


def seperate_yaml(filestring: str) -> tuple[dict[str, str], str]:
    """
    extract YAML heading from filestring, and return YAML as a dictionary and
    filestring with YAML header removed"""
    startindex = filestring.find("---")
    endindex = filestring.find("---", 5)
    yaml = ""
    body = ""
    if startindex != 0:
        return ({"": ""}, filestring)
    yamlstring = filestring[startindex+4:endindex-1]
    yaml = dict(subString.split(": ") for subString in yamlstring.split("\n"))
    body = filestring[endindex+4:]
    return (yaml, body)


def convert(inputpath: Path) -> tuple[dict[str, str], str]:
    """take a path to a plain text file in markdown,
    and return an html page based on 'htmlconfig.py'
    is dependant on 'seperate_yaml'"""
    if DEBUG:
        print(f"[DEBUG]: opening file {inputpath}")
    with open(inputpath, "r") as f:
        filestring = f.read()
        f.close()
    if DEBUG:
        print(f"[DEBUG]: reading file {inputpath}")
    yaml, bodymd = seperate_yaml(filestring)
    html_content_string = markdown(bodymd, extensions=MARKDOWN_EXTENTIONS)

    if DEBUG:
        print(f"[DEBUG]: extracted YAML heading {yaml}")
    if DEBUG:
        print("[DEBUG]: converted body to html")
    pagestring = createPageString(html_content_string)
    return yaml, pagestring


def makehtmlfile(infile:Path):
    global root
    yaml, pagestring = convert(infile)
    pagestring = addHashMarkToHTML(pagestring)
    if DEBUG:
        print("[DEBUG]: attempting to save file")
        print(infile)
    try:
        path = yaml['path']
        if root == "":
            root = htmlconfig.ROOT
        outputpath = f"{root}/{path}"
        with open(outputpath, "w") as f:
            f.write(pagestring)
            f.close()
        print(f"[HTML]: output at '{outputpath}'")
    except KeyError as exception:
        print(f"Error with file {infile}")
        print("path variable missing in file header")
        exit(1)
    except FileNotFoundError as exception:
        if DEBUG:
            print(f"[DEBUG]: {exception}")
            print("""
                [ERROR]: Directory path invalid.
                Check it exists, if not create it.""")
            exit(1)
        else:
            print("""
                [ERROR]: Directory path invalid.
                Check it exists, if not create it.
                Run with -v for DEBUG infomation")""")
            exit(1)


def main() -> None:
    global path, root
    files = list(Path("content/").glob("**/*.md"))
    if DEBUG:
        print(f"found files {files}, proceding with conversion")

    for infile in files:
        makehtmlfile(infile)
    if RSS:
        if DEBUG: print("generating RSS feed")
        makexmlfile(Path(htmlconfig.RSS_IN), Path(htmlconfig.RSS_OUT))


if __name__ == "__main__":
    main()
