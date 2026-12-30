<a href="https://shuangcai.cargo.site/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="art/shuang.png">
    <img src="art/shuang.gif" width="100%" alt="Shuang Cai · Creative technologist and electronics engineer · Robotics, embedded systems and physical computing">
  </picture>
</a>

I’m Shuang Cai, a creative technologist and electronics engineer. I design PCBs and write embedded C++ for mobile robots, electronic instruments and interactive installations. I’m a PhD student at Cornell University and previously designed product electronics at Tomorrow Lab.

[Portfolio](https://shuangcai.cargo.site/) · [CV](https://docs.google.com/document/d/1ckG8IuO2gF8t7Btzcph_PMOFzm5h0_l-OeMkAoEUMBE/view) · [Contact](https://shuangcai.cargo.site/about)

## Selected engineering projects

### [Stanchion](https://github.com/owochel/stanchion) · Mobile robotics

Our team built three robotic queue barriers that move together or follow one another with a delay. I designed the two-layer motor controller PCB and built a four-player simulation in Three.js and Node.js to explore how people navigate moving barriers.

At 180 rpm with 1/8 microstepping, each motor needs a step pulse every 208 µs. In an early prototype, I used the ESP32-S3’s RMT peripheral to generate those pulses independently of Wi-Fi traffic.

[Controller PCB](https://github.com/owochel/stanchion/tree/main/hardware/RevD/2026-v1) · [Early motor control prototype](https://github.com/owochel/stanchion/tree/4ddb31a21b210eba915cd90c97a293438f56c757/ArduinoCode/Stanchion_3Wheel_RMT_Controller) · [ESP-NOW firmware](https://github.com/owochel/stanchion/tree/main/ArduinoCode/Stanchion_Caterpillar) · [Simulation](https://github.com/owochel/stanchion#host-a-room)

### [Programmable Mist Maker](https://github.com/Dav1dyang/Programmable-Mist-Maker) · Open-source hardware

At ByProduct Lab, David Yang and I developed a kit that lets artists and educators control ultrasonic mist from a microcontroller. I created the Arduino library and added configurable inputs for battery sensing and push-button control. We taught participants to build and modify the kit at the 2025 Open Hardware Summit.

[Arduino library](https://github.com/owochel/MistMaker) · [Board designs](https://github.com/Dav1dyang/Programmable-Mist-Maker/tree/main/variants) · [Build guide](https://docs.byproductlab.com/) · [CHI 2026 paper](https://doi.org/10.1145/3772363.3798734)

### [Vape Synth](https://shuangcai.cargo.site/elf-synth-1) · Electronic instrument design

With David Rios, Kari Love and Becky Stern, I built two synthesizers from discarded vape electronics. One uses a 555 timer as an analog oscillator. The other uses a microcontroller with wireless connectivity. I co-led a workshop at ACM TEI 2026 where participants built their own instruments from reclaimed parts.

[Workshop paper](https://doi.org/10.1145/3731459.3779045) · [Interview in WIRED](https://www.wired.com/story/hackers-turning-dead-vapes-into-musical-synthesizers/)

## Project archive

<!-- directory:start -->

<details>
<summary><strong>Physical computing</strong> (3)</summary>

- [Machine Scent](https://github.com/owochel/MachineScent) — Using desktop activity to trigger a programmable scent diffuser
- [Scent Mapping](https://github.com/owochel/ScentMapping) — A web tool for collecting descriptions of scents
- [Heads Up Display](https://github.com/owochel/HeadsUpDispaly) — A wearable display for signaling a new idea

</details>

<details>
<summary><strong>Creative coding &amp; games</strong> (7)</summary>

- [10 PRINT](https://github.com/owochel/10PRINT) — Interactive maze generation with Lua and TIC-80 · [Try it](https://owochel.github.io/10PRINT/)
- [Turing Machine Simulator](https://github.com/owochel/Turing-Machine-Simulator) — A visual model of computation in TIC-80 · [Run it](https://owochel.github.io/Turing-Machine-Simulator/)
- [L’enfer, c’est les autres](https://github.com/owochel/l-enfer-c-est-les-autres) — A Processing game set inside a spinning box
- [Journey to the West](https://github.com/owochel/JOURNEY-TO-THE-WEST) — A VBA adaptation of The Oregon Trail
- [Pitfall!](https://github.com/owochel/pitfall) — A TIC-80 remake of the Atari game · [Play](https://owochel.github.io/pitfall/)
- [Quarantine](https://github.com/owochel/quarantine) — A game written in Lua · [Play](https://owochel.github.io/quarantine/)
- [Hello World](https://github.com/owochel/helloworld) — A virtual room built in TIC-80 · [Explore](https://owochel.github.io/helloworld/)

</details>

<details>
<summary><strong>Teaching &amp; coursework</strong> (5)</summary>

- [Open Call](https://github.com/owochel/opencall) — Course I taught at NYU Tisch Interactive Media Arts · [Course site](https://owochel.github.io/opencall/)
- [danceON](https://github.com/owochel/DanceOnE-Textbook) — A Quarto textbook on dance and creative coding · [Textbook](https://owochel.github.io/DanceOnE-Textbook/)
- [Light and Interactivity](https://github.com/owochel/light) — Experiments in lighting and interaction design · [Read](https://owochel.github.io/light/)
- [Reading and Writing Electronic Text](https://github.com/owochel/ReadingNWritingElectronicTexts) — Notebooks from Allison Parrish’s course
- [GitHub Pages](https://github.com/owochel/lightandinteractivity) — A site setup exercise

</details>

<details>
<summary><strong>Web projects</strong> (5)</summary>

- [vending shuang](https://github.com/owochel/vendingGiftCard) — An interactive vending machine that sells professional services as gift cards · [Visit](https://main--vendingshuang.netlify.app/)
- [Clean](https://github.com/owochel/clean) — A web inventory of everyday objects
- [Senior Thesis Show](https://github.com/owochel/invitation) — An interactive invitation · [View](https://owochel.github.io/invitation/)
- [Wedding Invitation](https://github.com/owochel/weddingInivitation) — A web invitation styled with CSS
- [RE-FEST](https://github.com/owochel/RE-FEST) — Digital assets for the RE-FEST festival

</details>

<!-- directory:end -->

---

[All repositories](https://github.com/owochel?tab=repositories)
