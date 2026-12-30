<div align="center">

<img width="100%" alt="ROS 2 Jazzy Course, University of Tehran" src="https://capsule-render.vercel.app/api?type=waving&color=0:22314E,100:8B1E3F&height=220&section=header&text=ROS%202%20Jazzy%20Course&fontColor=ffffff&fontSize=44&fontAlignY=36&desc=University%20of%20Tehran&descSize=18&descAlignY=57" />

<img alt="Core concepts and practical examples" src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=3B82F6&center=true&vCenter=true&width=600&lines=Core+Concepts+and+Practical+Examples;Nodes+%C2%B7+Topics+%C2%B7+Services;Parameters+%C2%B7+Launch+Files" />

![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-22314E?style=for-the-badge&logo=ros&logoColor=white)
![Python](https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Build](https://img.shields.io/badge/Build-colcon-9B59B6?style=for-the-badge)
![University](https://img.shields.io/badge/University_of-Tehran-8B1E3F?style=for-the-badge)

[![Stars](https://img.shields.io/github/stars/Arian-Ariakia/ROS2-Jazzy-Course?style=flat-square)](https://github.com/Arian-Ariakia/ROS2-Jazzy-Course/stargazers)
[![Forks](https://img.shields.io/github/forks/Arian-Ariakia/ROS2-Jazzy-Course?style=flat-square)](https://github.com/Arian-Ariakia/ROS2-Jazzy-Course/forks)
[![Last Commit](https://img.shields.io/github/last-commit/Arian-Ariakia/ROS2-Jazzy-Course?style=flat-square)](https://github.com/Arian-Ariakia/ROS2-Jazzy-Course/commits/main)

**[About](#-about)**  • **[Quick Start](#-quick-start)** • **[Topics](#-topics-covered)** • **[Course Info](#-course-information)**

</div>

---

## 📖 About

This repository contains practical code examples developed for the **Robotics course** at the **University of Tehran**. The materials introduce fundamental ROS 2 concepts and communication mechanisms through hands-on examples.

> [!NOTE]
> An educational resource for learning the fundamentals of ROS 2.


## 🚀 Quick Start

```bash
git clone https://github.com/Arian-Ariakia/ROS2-Jazzy-Course.git
cd ROS2-Jazzy-Course
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
```

<details>
<summary><b>▶️ Run the examples</b></summary>
<br>

Run `source install/setup.bash` in each new terminal.

```bash
# Publisher / Subscriber (two terminals)
ros2 run basics_py sensor
ros2 run basics_py monitor

# Service / Client (two terminals)
ros2 run basics_py calculator
ros2 run basics_py user_oop

# Launch files
ros2 launch basics_bringup temp.launch.xml
```

</details>

## 🎯 Topics Covered

| | Topic | Description |
|:---:|:---|:---|
| 🗂️ | **Workspaces & Packages** | Workspace organization and package creation |
| 🔵 | **Nodes** | Creating and managing ROS 2 nodes |
| 📡 | **Topics** | Publisher–subscriber communication |
| 🔁 | **Services** | Request–response communication |
| 🧱 | **Custom Interfaces** | Defining custom message and service interfaces |
| ⚙️ | **Parameters** | Configuring nodes using parameters |
| 🚀 | **Launch Files** | Launching and configuring multiple nodes |

## 🧩 Examples

- 🤖 **Simplified Robotic Grippers**
- 🐢 **Turtle Catching Game**

## 👨‍🏫 Course Information

<div align="center">

| 🏛️ University | 📘 Course | 👩‍🏫 Professor | 🧑‍💻 Teaching Assistant |
|:---:|:---:|:---:|:---:|
| University of Tehran | Robotics | Dr. Zahra Rahmati | [Arian Ariakia](https://github.com/Arian-Ariakia) |

</div>

## © Copyright

© 2026 Robotics Course, University of Tehran. All rights reserved.

These materials were prepared for educational use as part of the Robotics course. Reproduction, redistribution, or modification of these materials requires prior permission from the course owners.

<div align="center">

*Learning ROS 2 through practical examples.*

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:22314E,100:8B1E3F&height=110&section=footer" />

</div>
