

# Course Info

- Course Name: CSE 468, Computer Network Security
- Semester: Fall 2026
- Instructor: [Jed Crandall](https://jedcrandall.github.io)
- Meeting location: Tempe campus, PSH153
- Canvas is where to find other course info

# Syllabus

- The syllabus is [here](https://jedcrandall.github.io/courses/cse468fall2026/syllabus.pdf).

# Slides

- [Course intro](468firstday.pdf)
- [Fast Fourier Transforms (FFTs)](fft.pdf)
- [WiFi security, stream ciphers, info theory, birthday paradox](wififftandstreamciphersplusinfotheoryandbday.pdf)
- [DES and symmetric crypto through the 80s](symmetricryptothru80s.pdf)
- [More symmetric crypto: AES and cipher modes](aesciphermodes.pdf)
- [Diffie-Hellman, OTR, and Signal](dhotrsignal.pdf)
- [How to show your work for Exam 2](exam2-49-fermat-answered.pdf), and [here](exam2-49-completed.pdf) is an updated one with the full exam instructions and both questions solved while showing the work.
- [Shared Intermediary State Confusion (DNS cache poisoning as an example](sisc.pdf)
- [TLS certificates and RSA](certsandrsa.pdf)
- [Extended Euclidean Algorithm](euclidean.pdf)
- [A script](eea.py) to generate EEA examples [like this](euclidexample.pdf) (note that for p = 31 and q = 37, Euler's totient is 1080, hence the last example)
- [Secure hash functions and why not to use MD5](hash.pdf)
- [RSA and semantic security, e.g., OAEP](rsasemanticsecurity.pdf)
- [Port scans and side channels](portscansidechannels.pdf)
- [Web security, authentication, exploits](websecauth.pdf)
- [Network Intrusion Detection Systems and NIDS evasion](nidsintro.pdf)
- [Malware](malware.pdf)
- [Quantum computers, post-quantum crypto, quantum networks](quantum.pdf)


# Homework assignments

- Will be posted in Canvas only

# What we'll cover this semester

- WiFi security; and crypto from symmetric ciphers through Diffie-Hellman
    - Basic tool usage, including SDR software and Wireshark
    - Attacks on radio communications
    - Fourier transforms and Haddamard transforms
    - Wireless network security (case studies: WEP, WPA, WPA2, WPA3)
    - Secure hash functions and authentication, rogue certificates (as a preview for RSA and TLS)
    - Basic math of crypto (finite fields, modular exponentiation, information theory, birthday paradox)
    - Symmetric crypto (case studies: historical ciphers, DES, AES, RC4), including  stream ciphers, block chain modes, and linear and differential cryptanalysis
    - Fermat's Little Theorem and the Extended Euclidean Algorithm
    - Asymmetric crypto for key exchange (case study: Diffie-Hellman)
    - Logjam attack

- Securing network protocols (DNS, BGP, etc.) and sockets (TCP/IP, etc.); and crypto from perfect forward secrecy through RSA
    - Ring theory
    - RSA, non-repudiation, and semantic security
    - Padding Oracle Attacks
    - Basic tool usage, including tshark, tcpflow, Linux commands for investigating DNS
    - Physical, link, and routing layer security (case studies: ARP, BGP)
    - DNS security
    - DNSSEC and RPKI
    - Malleable encryption, perfect forward secrecy, future secrecy, and other advanced topics (case study: Signal messenger)

- Port scans, exploits, malware, and network intrusion detection
    - Basic tool usage, including nmap, Suricata, and Tor
    - Port scans
    - Denial of Service (DoS)
    - Side channel attacks
    - Firewalls
    - VPNs
    - NIDS and NIDS evasion
    - Internet censorship and evasion (case studies: China's Great Firewall, Russia's TSPU, Tor)
    - Analysis of encrypted traffic
    - Post tag systems
    - Exploits, malware, and targeted attacks
    - Ransomware attacks, crypto backdoors, and other topics in cryptovirology
    - Application security (case studies: TLS and SSH, including the xz backdoor)

- Quantum computers and networks
    - How not to shoot yourself in the eye with a laser
    - Quantum computing and its impact on cryptography
    - Quantum network security
    - Quantum Key Distribution
    - Quantum-safe cryptography
