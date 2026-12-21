

# Course Info

- Course Name: CSE 434, Computer Networks 
- Semester: Spring 2027
- Instructor: [Jed Crandall](https://jedcrandall.github.io)
- Meeting location: Tempe campus, EDC117
- Canvas is where to find other course info

# Syllabus

- The syllabus is [here](https://jedcrandall.github.io/courses/cse434spring2027/syllabus.pdf).

# Slides

- ...

# Homework assignments

- Will be posted in Canvas only

# What we'll cover this semester

- Application layer protocols and middleware layers
    - The OSI network stack and intro to networking
    - HTTP
    - Infrastructure: DNS, BGP, NTP
    - TLS
    - Other middleware protocols
    - ICMP
- Socket programming and Tor
    - Internet censorship, surveillance, and other information controls
    - Tor
    - Tor hidden services
    - Socket programming
- Transport layer protocols
    - UDP, and the basic of checksums, port, etc.
    - TCP flow control and other features
    - TCP congestion control (Reno, Tahoe, and CUBIC)
    - Token bucket filters, traffic shaping and policing
    - QUIC, DTLS, SCTP, and WebRTC
- Routing protocols and algorithms, network address translation (NAT)
    - Distance-vector and link-state protocols
    - NAT
    - Carrier-grade NAT, network packet processing hardware
- Link and physical layers
    - ARP, STP
    - Information theory
    - Backoff protocols
- Advanced Topics
    - Software Defined Networking
    - Subduction
    - Quantum networks
 
Tentatively, there will be five projects, and they will be:
- Set up a Linux virtual machine and take a tour of the OSI stack
- Write a socket program and demonstrate it over Tor hidden services
- Use token bucket filters to learn about TCP congestion control
- Add a local NAT layer and test Netfilter's state machine with conntrack
- Look at an SDR dump of a WiFi network
