from pathlib import Path
import json,re,sys
from common import GH, OWNER, repositories, clean

kind=Path('catalog.txt').read_text().strip()
esp='awesome-esp32-projects'
arduino='arduino-libraries'
maker='maker-projects'
dev='developer-tools'
titles={esp:'ESP32 projects',arduino:'Arduino libraries',maker:'Maker projects',dev:'Developer tools'}
intro={
 esp:'Pick a scene, game or device to build. Each project links to its source and setup instructions. Look for desktop simulators if you want to experiment before flashing a board.',
 arduino:'Find a building block for your next sketch. Start with [AsyncTask]('+GH+'Arduino-AsyncTask) to schedule work or [ReactiveArduino]('+GH+'Arduino-ReactiveArduino) to respond to events.',
 maker:'Build a robot, connect a camera or turn a small display into a dashboard. Open a project to check the parts and wiring.',
 dev:'Tools for working with hardware, generating code and building desktop apps. Try the [simulator](https://www.luisllamas.es/en/arduino-simulator/) directly in your browser.'}
groups={
 'Games':'Asteroids BellBounce BlockDrop BrickBreaker BubbleShooter FlappyBirds LightCycles Maze MazeChase MissileDefense Pinball Pong Pseudo3DRacer Snake SpaceInvasion SporeDuel TicTacToe',
 'Physics and motion':'BalancingBall BallPit Fluids FluidInk InvertedPendulum Liquids Mercury NewtonsCradle Particles Sand Slime SmokeChamber SoapBubble Tornado VerletRope WaterTank',
 'Living scenes':'Aquarium Bonsai FaceExpressions HammockRocker Jellyfish Panda Penguin Petuino PixelCity SleepyCat ZenGarden TideLife SnowGlobe',
 'Graphics and light':'Aurora Fire Kaleidoscope LavaLamp Lightning LightningStorm Mandelbrot ParticleFaces PhotonCube PlasmaBall Raycaster Render3D Wireframe Portal',
 'Science and space':'Atom BlackHole DNA Galaxy Globe Planetarium SolarFlare',
 'Instruments and displays':'CPU FlipClock Nixie Oscilloscope RetroAmp Sonar SpectrumAnalyzer Steampunk DotMonitor',
 'Agents and audio':'AgentGarden AgentInbox AIQuotaMonitor AIWalkieTalkie ApproveButton BabyCryDetector MCPServer OfflineWakeWord PocketTranslator PromptMacropad SoundClassifier',
 'Connected devices':'Camera-Webserver Examples FridgeWatch LearnColors PIDHeater RemoteCanvas RobotArm Twitch-Pixel VideoStreaming',
 'Props and celebrations':'ArcReactor Christmas DeathStar DeusExMachina DrStrangePortal EnterpriseD FluxCapacitor Halloween LightSaber NewYear2027 OneRing PipBoy Sauron Stargate Valentine WarpCore'}
def group(n,r):
    if kind==esp and (n.startswith('ESP32-') or n=='Arduino-TideLife'):
        return next((k for k,v in groups.items() if n.split('-',1)[1] in v.split()),'More projects')
    if kind==arduino:
        if n in 'Arduino-LiveSerial Arduino-ComCenter Arduino-GestorURLsAdicionalesDeTarjetas Arduino-Notepad-Syntax Arduino-TideLife'.split(): return
        if n.startswith('Arduino-') or n in ['ArduinoLinq','Arduino_FpsCounter','RTIMULib-Arduino'] or 'arduino-library' in r['topics']:
            if re.search('Timer|Task|Countdown|Stopwatch|StateMachine|Reactive|PropertyChange|Petri|Storyboard',n):return 'Timing and events'
            if re.search('Filter|Median|PID|Ema|Threshold|Waveform',n,re.I):return 'Signals and control'
            if re.search('Servo|Stepper|Sonar|BTS|I2C|Serial|Comma',n):return 'Devices and communication'
            if re.search('Spline|Triangle|Easing|Articulated|Interpolation|Gamma|Color',n):return 'Math and graphics'
            return 'Data and utilities'
    if kind==maker:
        if n.startswith(('OpenRobot','RobotCar','UnityOpenRobot','ESP32-RobotArm','ESP32-PID','ESP32-Inverted','ESP32-Balancing')):return 'Robotics and control'
        if n.startswith(('Raspberry','M5Paper','M5Stack','Pocket-Dongle','ESP32_TFT','ESP32_Faces')):return 'Displays and boards'
        if n.startswith(('OpenCV','ESP32-Camera','ESP32-Video','DEMO-ESP32-camera')):return 'Cameras and vision'
        if n.startswith(('ESP32-Agent','ESP32-AI','ESP32-Approve','ESP32-Fridge','ESP32-Sound','ESP32-Prompt','ESP32-Offline','ESP32-Pocket','ESP32-Baby','ESP32-MCP','ESP32-Remote','ESP32-Twitch')):return 'Connected devices'
        if n.startswith(('Demo-ESP32','DEMO-ESP32','Demo-M5','Demo-Digimon','ESP8266-Examples','ESP32-Examples','tutoriales-arduino')):return 'Tutorials and demos'
        if n.startswith('Anycubic'):return '3D printing'
    if kind==dev:
        if n in 'arduino-simulator-mcp Arduino_Raylib Arduino_Simulator mcu-avr-toolchain CSharp_Arduino_CLI Arduino-LiveSerial NppArduino ESP32-MCPServer SerialVideoPlayer Processing_IMU_9DOF_Viewer Arduino-GestorURLsAdicionalesDeTarjetas'.split():return 'Embedded development'
        if n in 'DeepSeek-NET BluetoothLENet iDotMatrixNET MagicHomeNet Mjpeg_Decoder_NET SmartLifeNet TrionesNET NET6-Resource-monitor'.split():return 'Libraries for .NET'
        if n in 'DtoGenerator open-api-generator PngToCss bg-remove-cleaner SyncFolder-Script GCode-Notepad-Syntax Arduino-Notepad-Syntax Markdown-notepad-syntax webview2-compare'.split():return 'Code and assets'
        if n.startswith(('TanStack-Table-','Demo-Hybrid-')):return 'UI examples'

fallback={
 "ESP32-Camera-Webserver":"Serve an ESP32 camera feed over HTTP.",
 "ESP32-Twitch-Pixel":"Connect a pixel display to Twitch.",
 "Arduino_FpsCounter":"Measure frame rates in Arduino sketches.",
 "Arduino-AsyncSerial":"Asynchronous serial communication (work in progress).",
 "Arduino_Simulator":"Arduino simulation project.",
 "bg-remove-cleaner":"Clean up images after background removal.",
 "open-api-generator":"Code generation from OpenAPI definitions.",
 "PngToCss":"Convert PNG graphics to CSS.",
 "SyncFolder-Script":"Synchronize folders with a script.",
 "webview2-compare":"Compare WebView2 integrations.",
 "BluetoothLENet":"Bluetooth Low Energy from .NET.",
 "MagicHomeNet":"Control Magic Home devices from .NET.",
 "Mjpeg_Decoder_NET":"Decode Motion JPEG streams in .NET.",
 "NET6-Resource-monitor":"Monitor system resources with .NET 6.",
 "SmartLifeNet":"Smart Life integration for .NET.",
 "Anycubic-i3-Mega-Marlin-Configuration":"Marlin configuration for the Anycubic i3 Mega.",
 "Demo-Digimon-IoT":"IoT demo with a virtual pet.",
 "Demo-ESP32-NET6-Connections":"Connect an ESP32 to a .NET 6 application.",
 "Demo-ESP32-TFT-2.8-LVGL":"Build an LVGL interface on a 2.8-inch TFT.",
 "tutoriales-arduino-luisllamas_es":"Companion code for the Arduino tutorials.",
 "OpenCV-Ball-Tracking":"Track a ball with OpenCV.",
 "OpenCV-Face-Detection":"Detect faces in camera images.",
 "OpenCV-Motion-Detection":"Detect motion in a video stream.",
 "OpenRobot":"OpenRobot robotics project.",
 "OpenRobot_V2":"Second iteration of OpenRobot.",
 "RobotCar":"Robotic car project.",
 "UnityOpenRobot":"OpenRobot project for Unity.",
 "ESP32_Faces":"Display animated faces on ESP32.",
 "M5Stack-CoreS3-Cam_Stream_Demo":"Stream camera images from a CoreS3.",
 "M5Stack-CoreS3-Factory_Test":"Test the CoreS3 hardware.",
 "Raspberry-Pi-TFT-PyGame":"Draw to a TFT screen with Pygame on Raspberry Pi."}

def describe(n,r):
    if n.startswith("TanStack-Table-"):return "Build a TanStack table with "+n[15:].replace("-"," ")+"."
    if n.startswith("Demo-Hybrid-"):return "Combine WPF, WebView2 and ASP.NET with "+n.split("-")[-1]+"."
    if "notepad-syntax" in n.lower():return "Syntax highlighting for "+n.split("-")[0]+" in Notepad++."
    return fallback.get(n) or r["description"] or ""

def render(repos):
    sections={}
    for n,r in sorted(repos.items(),key=lambda i:i[0].lower()):
        key=group(n,r)
        if key: sections.setdefault(key,[]).append(n)
    assert len(sections)>=3
    nav=' · '.join(f'[{v}]({GH}{k})' for k,v in titles.items() if k!=kind)
    text=f'[Luis Llamas]({GH[:-1]})  /  [luisllamas.es](https://www.luisllamas.es/)\n\n# {titles[kind]}\n\n{intro[kind]}\n\n'
    if kind==esp:
        text+=Path('gallery.md').read_text(encoding='utf8')+'\n\n'
    text+=' · '.join(f'[{k} ({len(v)})](#{k.lower().replace(" ","-")})' for k,v in sections.items())+'\n\n'
    demos=json.loads(Path('boards.json').read_text()) if kind==esp else {}
    for key,names in sections.items():
        text+=f'## {key}\n\n'
        if kind==esp:
            page='README-'+key.lower().replace(' ','-')+'.md'
            text+=f'[Open the animated gallery]({page})\n\n'
            gallery=f'[← ESP32 projects](README.md)\n\n# {key}\n\n'
        for n in names:
            r=repos[n]
            desc=clean(describe(n,r))
            label=n.split('-',1)[1] if kind==esp else n
            link=f'[{label}]({GH}{n})'
            info=' — '+desc if desc else ''
            text+=f'- **{link}**{info}\n'
            if kind==esp:
                image,board=demos.get(n,('',''))
                gallery+=f'### {link}\n\n'
                if n not in demos:
                    try:
                        from common import fetch
                        readme=fetch(f"https://raw.githubusercontent.com/{OWNER}/{n}/{r['default_branch']}/README.md")
                        if 'docs/images/demo.gif' in readme:
                            image='docs/images/demo.gif'
                        board=', '.join(dict.fromkeys(re.findall(r'M5StickC Plus2?|CoreS3|Core2|ESP32-S3',readme[:1800])))
                    except OSError:
                        print('No demo metadata for',n)
                if image:
                    src=f"https://raw.githubusercontent.com/{OWNER}/{n}/{r['default_branch']}/{image}"
                    gallery+=f'<a href="{GH}{n}"><img width="360" src="{src}" alt="{label}"></a>\n\n'
                gallery+=f'{desc}\n\n**Hardware** · {board or "ESP32"} · [Setup and source]({GH}{n})\n\n'
        if kind==esp:Path(page).write_text(gallery,encoding='utf8')
        text+='\n'
    Path('README.md').write_text(text+'---\n\n'+nav+'\n',encoding='utf8')
    print(kind,sum(map(len,sections.values())))

if __name__=='__main__':
    render(repositories())
