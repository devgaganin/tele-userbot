# PEGASUS

<div align="center">
  
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-2.0+-green.svg)](https://pyrogram.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Pegasus is a personal Telegram userbot based on [devgaganin/tele-userbot](https://github.com/devgaganin/tele-userbot).**

It includes commands for automation, media management, group administration, and personal utilities. Use it only with an account and chats you are authorized to manage, and follow Telegram's Terms of Service.

</div>

## ✨ Features

- 🔧 **Pro Commands** - Comprehensive command library
- 🤖 **Automation** - Auto replies, filters, scheduled tasks
- 💾 **Media Management** - Save, organize, and manage media files
- 🛡️ **Privacy & Security** - Ghost mode, anti-spam, user blocking
- 🎮 **Entertainment** - Games, jokes, ASCII art, and fun commands
- 🌐 **Search & Translation** - Multi-platform search and language tools
- 👑 **Administration** - Full group management capabilities
- 📝 **Notes & Reminders** - Personal productivity tools
- 🔌 **Custom Addons** - Extensible plugin system
- ⚡ **High Performance** - Fast and lightweight

## 📋 Complete Command List

### 👑 Administration Commands (22)
| Command | Usage | Description |
|---------|-------|-------------|
| `.ban` | `.ban [reply/user_id]` | Ban user from group |
| `.unban` | `.unban [user_id]` | Unban user from group |
| `.kick` | `.kick [reply/user_id]` | Kick user from group |
| `.promote` | `.promote [reply/user_id] [role]` | Promote user to admin |
| `.demote` | `.demote [reply/user_id]` | Demote admin to member |
| `.roles` | `.demote` | List the roles and usages |
| `.pin` | `.pin [reply]` | Pin replied message |
| `.unpin` | `.unpin [reply]` | Unpin replied message |
| `.vc` | `.vc` | Turn on voice chat |
| `.mute` | `.mute [reply/user_id] [time]` | Mute user for specified time |
| `.unmute` | `.unmute [reply/user_id]` | Unmute user |
| `.purge` | `.purge [reply]` | Delete messages from replied message |
| `.del` | `.del [reply]` | Delete replied message |
| `.lock` | `.lock [permission]` | Lock chat permissions |
| `.unlock` | `.unlock [permission]` | Unlock chat permissions |
| `.admins` | `.admins` | List all group admins |
| `.bots` | `.bots` | List all bots in group |
| `.users` | `.users` | List all users in group |
| `.zombies` | `.zombies` | Find deleted accounts |
| `.delservice` | `.delservice [on/off or direct` | Service messages deletion on off|
| `.keepservice` | `.keepservice [serive type eg. voice_chat]` | to keep service type from deletion |
| `.servicestatus` | `.servicestatus` | Get current status of deletion |
| `.settitle` | `.settitle [title]` | Set group title |
| `.restoretitle` | `.restoretitle` | Restore original title |
| `.welcome` | `.welcome [on/off] [msg]` | Set welcome message |
| `.goodbye` | `.goodbye [on/off] [msg]` | Set goodbye message |
| `.filter` | `.filter [trigger] [response]` | Add auto-response filter |
| `.filters` | `.filters` | List all active filters |
| `.stop` | `.stop [trigger]` | Remove filter |

### 💾 Media & Storage Commands (7)
| Command | Usage | Description |
|---------|-------|-------------|
| `.save` | `.save [reply]` | Save media file |
| `.get` | `.get [file_id]` | Retrieve saved file |
| `.files` | `.files` | List all saved files |
| `.delmedia` | `.delmedia [file_id]` | Delete saved media |
| `.cloud` | `.cloud` | Access cloud storage menu |
| `.backup` | `.backup` | Backup all userbot data |
| `.restore` | `.restore` | Restore from backup |

### 🛡️ Privacy & Security Commands (10)
| Command | Usage | Description |
|---------|-------|-------------|
| `.block` | `.block [reply/user_id]` | Block user |
| `.unblock` | `.unblock [user_id]` | Unblock user |
| `.blocked` | `.blocked` | List blocked users |
| `.afk` | `.afk [reason]` | Set AFK mode with reason |
| `.unafk` | `.unafk` | disable AFK mode |
| `.ghost` | `.ghost [on/off]` | Toggle ghost mode |
| `.antispam` | `.antispam [on/off]` | Toggle anti-spam protection |
| `.captcha` | `.captcha [on/off]` | Enable CAPTCHA for new users |
| `.report` | `.report [reply]` | Report message to admins |
| `.whitelist` | `.whitelist [user_id]` | Add user to whitelist |

### 🤖 Automation & Custom Commands (12)
| Command | Usage | Description |
|---------|-------|-------------|
| `.autoreply` | `.autoreply [trigger] [response]` | Set automatic reply |
| `.delreply` | `.delreply [trigger]` | Delete auto reply |
| `.replies` | `.replies` | List all auto replies |
| `.alias` | `.alias [name] [command]` | Create command alias |
| `.unalias` | `.unalias [name]` | Remove command alias |
| `.aliases` | `.aliases` | List all aliases |
| `.menu` | `.menu [name] [buttons]` | Create custom menu |
| `.menus` | `.menus` | List all custom menus |
| `.reaction` | `.reaction [trigger] [emoji]` | Set auto reaction |
| `.delreaction` | `.delreaction [trigger]` | Delete auto reaction |
| `.schedule` | `.schedule [time] [command]` | Schedule command execution |
| `.unschedule` | `.unschedule [id]` | Cancel scheduled task |
| `.tasks` | `.tasks` | List scheduled tasks |

### 📝 Notes & Reminders Commands (8)
| Command | Usage | Description |
|---------|-------|-------------|
| `.note` | `.note [name] [content]` | Save a note |
| `.getnote` | `.getnote [name]` | Retrieve saved note |
| `.delnote` | `.delnote [name]` | Delete note |
| `.notes` | `.notes` | List all saved notes |
| `.remind` | `.remind [time] [message]` | Set reminder |
| `.reminders` | `.reminders` | List all reminders |
| `.todo` | `.todo [task]` | Add task to todo list |
| `.todos` | `.todos` | List todo items |
| `.done` | `.done [id]` | Mark todo as completed |

### 🌐 Search & Translation Commands (11)
| Command | Usage | Description |
|---------|-------|-------------|
| `.search` | `.search [query]` | Search YouTube videos |
| `.tr` | `.tr [language] [text]` | Translate text |
| `.wiki` | `.wiki [query]` | Search Wikipedia |
| `.img` | `.img [query]` | Search images |
| `.weather` | `.weather [city]` | Get weather information |
| `.ud` | `.ud [word]` | Urban Dictionary lookup |
| `.define` | `.define [word]` | Dictionary definition |
| `.syn` | `.syn [word]` | Find synonyms |
| `.ant` | `.ant [word]` | Find antonyms |
| `.news` | `.news [category]` | Get latest news |
| `.rss` | `.rss [url]` | Add RSS feed |
| `.feeds` | `.feeds` | List RSS feeds |

### 👤 Profile & Presence Commands (10)
| Command | Usage | Description |
|---------|-------|-------------|
| `.setbio` | `.setbio [text]` | Set profile bio |
| `.setpic` | `.setpic [reply/photo]` | Set profile picture |
| `.setname` | `.setname [first] [last]` | Set display name |
| `.username` | `.username [username]` | Set username |
| `.qr` | `.qr [text]` | Generate QR code |
| `.readqr` | `.readqr [reply]` | Read QR code |
| `.avatar` | `.avatar [user_id]` | Get user avatar |
| `.status` | `.status [text]` | Set custom status |
| `.clone` | `.clone [user_id]` | Clone user profile |
| `.revert` | `.revert` | Revert profile changes |

### 🎮 Entertainment & Fun Commands (23)
| Command | Usage | Description |
|---------|-------|-------------|
| `.quote` | `.quote` | Get random quote |
| `.addquote` | `.addquote [text]` | Add custom quote |
| `.delquote` | `.delquote [id]` | Delete custom quote |
| `.myquotes` | `.myquotes` | List your quotes |
| `.joke` | `.joke` | Get random joke |
| `.fact` | `.fact` | Get random fact |
| `.meme` | `.meme` | Get random meme |
| `.ascii` | `.ascii [text]` | Convert text to ASCII art |
| `.reverse` | `.reverse [text]` | Reverse text |
| `.mock` | `.mock [text]` | Create mocking text |
| `.vapor` | `.vapor [text]` | Convert to vaporwave text |
| `.clap` | `.clap [text]` | Add claps between words |
| `.emojify` | `.emojify [text]` | Add random emojis |
| `.spoiler` | `.spoiler [text]` | Create spoiler text |
| `.password` | `.password [length]` | Generate random password |
| `.hash` | `.hash [text]` | Generate text hash |
| `.base64` | `.base64 [encode/decode] [text]` | Base64 encoding/decoding |
| `.leet` | `.leet [text]` | Convert to 1337 speak |
| `.flip` | `.flip [text]` | Flip text upside down |
| `.cowsay` | `.cowsay [text]` | ASCII cow says text |
| `.roll` | `.roll [dice]` | Roll dice |
| `.8ball` | `.8ball [question]` | Magic 8 ball |
| `.choose` | `.choose [option1\|option2]` | Random choice picker |

### ⚙️ Utilities & Tools Commands (22)
| Command | Usage | Description |
|---------|-------|-------------|
| `.calc` | `.calc [expression]` | Calculator |
| `.ping` | `.ping` | Check bot response time |
| `.leave` | `.leave` | Leave current chat |
| `.echo` | `.echo [text]` | Echo message |
| `.type` | `.type [text]` | Typing animation |
| `.alive` | `.alive` | Check bot status |
| `.short` | `.short [url]` | Shorten URL |
| `.expand` | `.expand [url]` | Expand shortened URL |
| `.spb` | `.spb [user_id]` | Check SpamWatch ban |
| `.whois` | `.whois [user_id]` | Advanced user information |
| `.id` | `.id [reply/user_id]` | Get user/chat IDs |
| `.info` | `.info [reply/user_id]` | Detailed user info |
| `.stats` | `.stats` | Group statistics |
| `.invite` | `.invite [user_id]` | Invite user to group |
| `.export` | `.export [chat_id]` | Export chat members |
| `.import` | `.import [file]` | Import member list |
| `.ss` | `.ss [url]` | Take website screenshot |
| `.currency` | `.currency [amount] [from] [to]` | Currency converter |
| `.time` | `.time [location]` | Get current time |
| `.domain` | `.domain [domain]` | Domain information |
| `.ip` | `.ip [ip_address]` | IP address lookup |
| `.whoisdomain` | `.whoisdomain [domain]` | Whois domain lookup |

### 🔧 Developer & Advanced Commands (12)
| Command | Usage | Description |
|---------|-------|-------------|
| `.eval` | `.eval [code]` | Evaluate Python code |
| `.exec` | `.exec [code]` | Execute Python code |
| `.shell` | `.shell [command]` | Execute shell command |
| `.restart` | `.restart` | Restart userbot |
| `.update` | `.update` | Update userbot |
| `.logs` | `.logs` | Get bot logs |
| `.sysinfo` | `.sysinfo` | System information |
| `.speedtest` | `.speedtest` | Network speed test |
| `.pingall` | `.pingall` | Ping all group members |
| `.broadcast` | `.broadcast [message]` | Broadcast message |
| `.cleanup` | `.cleanup` | Clean temporary files |
| `.debug` | `.debug [on/off]` | Toggle debug mode |

### 📱 Custom Addons Commands (6)
| Command | Usage | Description |
|---------|-------|-------------|
| `.addon` | `.addon [name]` | Load custom addon |
| `.addons` | `.addons` | List available addons |
| `.createaddon` | `.createaddon [name]` | Create new addon |
| `.editaddon` | `.editaddon [name]` | Edit existing addon |
| `.deleteaddon` | `.deleteaddon [name]` | Delete addon |
| `.reloadaddons` | `.reloadaddons` | Reload all addons |

**Total: 120+ Commands across 11 categories**

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Telegram API credentials
- Unsplash API key (optional, for image features)

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/devgaganin/tele-userbot.git
   cd tele-userbot
   ```

2. **Install dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Configure Pegasus**

   Get your Telegram API credentials from [my.telegram.org](https://my.telegram.org/), then set these environment variables. Keep your session string private and never commit credentials to the repository.

   PowerShell:
   ```powershell
   $env:API_ID = "your_api_id"
   $env:API_HASH = "your_api_hash"
   $env:SESSION_STRING = "your_session_string"
   ```

   macOS/Linux:
   ```bash
   export API_ID="your_api_id"
   export API_HASH="your_api_hash"
   export SESSION_STRING="your_session_string"
   ```

   `UNSPLASH_KEY` is optional and enables the `.img` command.

4. **Run the bot**
   ```bash
   python3 main.py
   ```

## 🚀 Deployment Guide

### Heroku Deployment

1. **Create a new Heroku app**
   ```bash
   heroku create your-app-name
   ```

2. **Connect your GitHub repository**
   - Go to Heroku Dashboard
   - Select your app
   - Go to "Deploy" tab
   - Connect to GitHub and select `devgaganin/tele-userbot`

3. **Set environment variables**
   - Go to "Settings" tab
   - Click "Reveal Config Vars"
   - Add the following variables:
     ```
     API_ID = your_api_id
     API_HASH = your_api_hash
     SESSION_STRING = your_session_string
     UNSPLASH_KEY = your_unsplash_key (optional)
     ```

4. **Deploy the app**
   - Go back to "Deploy" tab
   - Click "Deploy Branch" or enable automatic deploys

### Koyeb Deployment

1. **Connect your repository**
   - Sign up at [Koyeb](https://koyeb.com)
   - Create new app from GitHub
   - Select `devgaganin/tele-userbot` repository

2. **Configure environment variables**
   ```
   API_ID = your_api_id
   API_HASH = your_api_hash
   SESSION_STRING = your_session_string
   UNSPLASH_KEY = your_unsplash_key (optional)
   PORT = 5000
   ```

3. **Set build settings**
   - Build command: `pip install -r requirements.txt`
   - Run command: `python3 main.py`
   - Port: `5000`

4. **Deploy the application**

### Railway Deployment

1. **Connect repository**
   - Sign up at [Railway](https://railway.app)
   - Create new project from GitHub
   - Select `devgaganin/tele-userbot`

2. **Set environment variables**
   ```
   API_ID = your_api_id
   API_HASH = your_api_hash
   SESSION_STRING = your_session_string
   UNSPLASH_KEY = your_unsplash_key (optional)
   PORT = 5000
   ```

3. **Configure settings**
   - Railway will auto-detect Python
   - Ensure port is set to `5000`
   - Deploy automatically

### Render Deployment

1. **Create new web service**
   - Sign up at [Render](https://render.com)
   - Create new "Web Service"
   - Connect `devgaganin/tele-userbot` repository

2. **Configure build settings**
   - Build command: `pip install -r requirements.txt`
   - Start command: `python3 main.py`

3. **Set environment variables**
   ```
   API_ID = your_api_id
   API_HASH = your_api_hash
   SESSION_STRING = your_session_string
   UNSPLASH_KEY = your_unsplash_key (optional)
   PORT = 5000
   ```

4. **Deploy the service**

### VPS Deployment (Ubuntu/Debian)

1. **Update system and install Python**
   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install python3 python3-pip git -y
   ```

2. **Clone and setup**
   ```bash
   git clone https://github.com/devgaganin/tele-userbot.git
   cd tele-userbot
   pip3 install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   nano config.py  # Edit with your credentials
   ```

4. **Run with screen (persistent session)**
   ```bash
   screen -S userbot
   python3 main.py
   # Press Ctrl+A then D to detach
   ```

### Docker Deployment

1. **Create Dockerfile** (if not included)
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 5000
   CMD ["python3", "main.py"]
   ```

2. **Build and run**
   ```bash
   docker build -t tele-userbot .
   docker run -d -p 5000:5000 --name userbot tele-userbot
   ```

### Getting Session String

Generate the session string locally so it is not exposed to a third-party service. After installing the dependencies, run this Python snippet and follow the Telegram login prompts:

```python
from pyrogram import Client

with Client("pegasus_session", api_id=12345, api_hash="your_api_hash", in_memory=True) as client:
    print(client.export_session_string())
```

Replace the API values with your credentials, then store the printed session string in the `SESSION_STRING` environment variable. Treat it like your Telegram password.

## 📖 Usage

### Basic Commands
```
.help                    # Show main help menu
.help [category]         # Show specific category commands
.help admin             # Show administration commands
.help all               # Show all commands in separate messages
```

### Example Commands
```
.ban @username          # Ban a user
.save                   # Save replied media
.tr en Hello           # Translate to English
.joke                  # Get a random joke
.calc 2+2              # Calculator
.weather London        # Get weather info
.remind 1h Meeting     # Set reminder
.quote                 # Random quote
```

## 🔧 Configuration

### Environment Variables
Set these environment variables before starting Pegasus:

| Variable | Description | Required |
|----------|-------------|----------|
| `API_ID` | Telegram API ID from my.telegram.org | Yes |
| `API_HASH` | Telegram API Hash from my.telegram.org | Yes |
| `SESSION_STRING` | Pyrogram session string | Yes |
| `UNSPLASH_KEY` | Unsplash API key for image features | No |

### Custom Configuration
- Modify command prefixes in main code
- Add custom commands in the addons system
- Configure auto-replies and filters
- Set up custom menus and aliases

## 🏗️ Project Structure

```
pegasus/
├── main.py              # Single file containing all bot functionality
├── config.py            # Configuration file
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

**Note**: This is an advanced standalone userbot - everything is contained in a single `main.py` file for simplicity and portability.

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Areas for Contribution
- 🔌 **Raw API Usage** - Implement more Telegram Bot API features
- 🆕 **New Features** - Add new commands and functionality
- 🐛 **Bug Fixes** - Report and fix issues
- 📚 **Documentation** - Improve docs and examples
- 🧪 **Testing** - Help test new features and updates
- 🔄 **Module Updates** - Keep dependencies updated

### How to Contribute
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow Python PEP 8 style guidelines
- Add proper error handling
- Include docstrings for new functions
- Test your changes thoroughly
- Update documentation if needed

## 📝 Module Updates Needed

This project needs updates in the following areas:

- [ ] **Raw API Integration** - More direct Telegram API usage
- [ ] **Async Optimization** - Better async/await implementation  
- [ ] **Database Integration** - SQLite/MongoDB support
- [ ] **Plugin System** - Enhanced addon architecture
- [ ] **Error Handling** - Comprehensive exception management
- [ ] **Logging System** - Better logging and debugging
- [ ] **Security Features** - Enhanced privacy and security
- [ ] **Performance** - Optimization and caching
- [ ] **UI/UX** - Better command interfaces
- [ ] **Documentation** - More examples and tutorials

## 🧪 Tested Version

- **Python**: 3.8, 3.9, 3.10, 3.11
- **Pyrogram**: 2.0+
- **Platform**: Linux, Windows, macOS
- **Telegram**: Latest stable version

## ⚠️ Disclaimer

- This is a **standalone userbot project** for personal use
- Use at your own risk and responsibility
- Follow Telegram's Terms of Service
- Not affiliated with Telegram
- Educational purposes only

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Links

- **Developer**: [@devgaganin](https://github.com/devgaganin)
- **Upstream project**: [devgaganin/tele-userbot](https://github.com/devgaganin/tele-userbot)
- **Issues**: [Report Issues](https://github.com/devgaganin/tele-userbot/issues)
- **Discussions**: [GitHub Discussions](https://github.com/devgaganin/tele-userbot/discussions)

## 🌟 Support

If you find this project helpful, please:
- ⭐ Star the repository
- 🍴 Fork and contribute
- 📢 Share with others
- 🐛 Report issues
- 💡 Suggest new features

---

<div align="center">

**Pegasus is based on [devgaganin/tele-userbot](https://github.com/devgaganin/tele-userbot).**

**[⬆ Back to Top](#pegasus)**

</div>
