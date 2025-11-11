# Disclaimer: This code is for learning and research purposes only. Users must comply with the following principles:
# 1. Not for any commercial use.
# 2. Must comply with the target platform's terms of use and robots.txt rules when using.
# 3. Must not perform large-scale crawling or cause operational disruption to the platform.
# 4. Must reasonably control request frequency to avoid unnecessary burden on the target platform.
# 5. Must not be used for any illegal or improper purposes.
#
# For detailed license terms, please refer to the LICENSE file in the project root directory.
# Using this code indicates that you agree to comply with the above principles and all terms in the LICENSE.

# Base configuration
PLATFORM = "xhs"  # Platform: xhs | dy | ks | bili | wb | tieba | zhihu
KEYWORDS = "BTS"  # Keyword search configuration, separated by English commas
LOGIN_TYPE = "qrcode"  # qrcode or phone or cookie
COOKIES = ""
CRAWLER_TYPE = (
    "search"  # Crawler type: search(keyword search) | detail(post details) | creator(creator homepage data)
)
# Whether to enable IP proxy
ENABLE_IP_PROXY = False

# Proxy IP pool count
IP_PROXY_POOL_COUNT = 2

# Proxy IP provider name
IP_PROXY_PROVIDER_NAME = "kuaidaili"  # kuaidaili | wandouhttp

# Set to True to not open browser (headless browser)
# Set to False to open a browser
# For Xiaohongshu: If QR code login keeps failing, open browser and manually pass the slider verification
# For Douyin: If it keeps showing failure, open browser to check if phone number verification appears after QR code login, if so, manually pass it and try again.
HEADLESS = False

# Whether to save login state
SAVE_LOGIN_STATE = True

# ==================== CDP (Chrome DevTools Protocol) Configuration ====================
# Whether to enable CDP mode - Use user's existing Chrome/Edge browser for crawling, providing better anti-detection capability
# After enabling, it will automatically detect and launch the user's Chrome/Edge browser, controlled through CDP protocol
# This method uses a real browser environment, including user's extensions, cookies, and settings, greatly reducing the risk of detection
ENABLE_CDP_MODE = False

# CDP debug port for communication with browser
# If the port is occupied, the system will automatically try the next available port
CDP_DEBUG_PORT = 9222

# Custom browser path (optional)
# If empty, the system will automatically detect the installation path of Chrome/Edge
# Windows example: "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
# macOS example: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CUSTOM_BROWSER_PATH = ""

# Whether to enable headless mode in CDP mode
# Note: Even if set to True, some anti-detection features may not work well in headless mode
CDP_HEADLESS = False

# Browser launch timeout (seconds)
BROWSER_LAUNCH_TIMEOUT = 60

# Whether to automatically close browser when program ends
# Set to False to keep browser running for debugging
AUTO_CLOSE_BROWSER = True

# Data save type option configuration, supports four types: csv, db, json, sqlite. It's best to save to DB, which has deduplication functionality.
SAVE_DATA_OPTION = "json"  # csv or db or json or sqlite

# User browser cache browser file configuration
USER_DATA_DIR = "%s_user_data_dir"  # %s will be replaced by platform name

# Starting page number for crawling, default starts from first page
START_PAGE = 1

# Control the number of videos/posts to crawl
CRAWLER_MAX_NOTES_COUNT = 15

# Control the number of concurrent crawlers
MAX_CONCURRENCY_NUM = 1

# Whether to enable media crawling mode (includes image or video resources), media crawling is disabled by default
ENABLE_GET_MEIDAS = False

# Whether to enable comment crawling mode, comment crawling is enabled by default
ENABLE_GET_COMMENTS = True

# Control the number of first-level comments to crawl (per video/post)
CRAWLER_MAX_COMMENTS_COUNT_SINGLENOTES = 10

# Whether to enable second-level comment crawling mode, second-level comment crawling is disabled by default
# For older versions of the project that used db, refer to schema/tables.sql line 287 to add table fields
ENABLE_GET_SUB_COMMENTS = False

# Word cloud related
# Whether to enable generating comment word cloud
ENABLE_GET_WORDCLOUD = False
# Custom words and their grouping
# Add rule: xx:yy where xx is the custom word group to add, yy is the group name to assign xx to.
CUSTOM_WORDS = {
    "零几": "年份",  # Recognize "零几" as a whole
    "高频词": "专业术语",  # Example custom word
}

# Stop words file path
STOP_WORDS_FILE = "./docs/hit_stopwords.txt"

# Chinese font file path
FONT_PATH = "./docs/STZHONGS.TTF"

# Crawling interval time
CRAWLER_MAX_SLEEP_SEC = 2

from .bilibili_config import *
from .xhs_config import *
from .dy_config import *
from .ks_config import *
from .weibo_config import *
from .tieba_config import *
from .zhihu_config import *
