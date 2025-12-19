from pyscript import display, document

club_info = {
    "chess": {
        "name": "Chess Club",
        "description": "A club for chess enthusiasts of all skill levels.",
        "meeting_time": "Every Wednesday 3:30-5:00 PM",
        "location": "10C Classroom",
        "advisor": "Mr. Santos",
        "members": 20,
        "category": "Academic",
        "poster": "1.png"
    },
    "theatro": {
        "name": "Theatro Club",
        "description": "For students interested in theater, acting, and stage production.",
        "meeting_time": "Every Monday and Thursday 4:00-6:00 PM",
        "location": "Junior High Auditorium",
        "advisor": "Ms. Evangelista",
        "members": 22,
        "category": "Arts",
        "poster": "2.png"
    },
    "robotics": {
        "name": "Robotics Club",
        "description": "Design, build, and program robots for competitions.",
        "meeting_time": "Every Tuesday 3:45-5:30 PM",
        "location": "Computer Lab",
        "advisor": "Ms. Pasco",
        "members": 18,
        "category": "Academic",
        "poster": "3.png"
    },
    "debate": {
        "name": "Debate Club",
        "description": "Develop public speaking and argumentation skills.",
        "meeting_time": "Every Friday 3:30-5:00 PM",
        "location": "9R Classroom",
        "advisor": "Ms. Carabot",
        "members": 12,
        "category": "Academic",
        "poster": "4.png"
    },
    "art": {
        "name": "Art Club",
        "description": "Explore various art mediums and techniques.",
        "meeting_time": "Every Wednesday 3:45-5:15 PM",
        "location": "ArtS classroom",
        "advisor": "Mr. Balajadia",
        "members": 20,
        "category": "Arts",
        "poster": "5.png"
    },
    "homemakers": {
        "name": "Homemakers Club",
        "description": "A club focused on teaching life skills such as cooking, sewing, budgeting, and home management.",
        "meeting_time": "Every Tuesday 4:00-5:30 PM",
        "location": "TLE Room",
        "advisor": "Ms. Ramos",
        "members": 15,
        "category": "Lifestyle",
        "poster": "6.png"
    },
    "glee": {
        "name": "Glee Club",
        "description": "A group of talented singers and performers who express creativity through music and choral performances.",
        "meeting_time": "Every Thursday 4:00-6:00 PM",
        "location": "Music Room",
        "advisor": "Mr. Bautista",
        "members": 25,
        "category": "Arts",
        "poster": "7.png"
    },
    "dance": {
        "name": "Dance Club",
        "description": "A club for students passionate about dancing, choreography, and performing in school events.",
        "meeting_time": "Every Monday and Friday 4:00-5:30 PM",
        "location": "Gymnasium",
        "advisor": "Ms. De Vera",
        "members": 28,
        "category": "Arts",
        "poster": "8.png"
    },
    "science": {
        "name": "Science Explorers Club",
        "description": "Encourages curiosity through experiments, projects, and discussions about scientific discoveries.",
        "meeting_time": "Every Wednesday 3:45-5:15 PM",
        "location": "10I Classroom",
        "advisor": "Mr. Cruz",
        "members": 19,
        "category": "Academic",
        "poster": "9.png"
    },
    "mathematics": {
        "name": "Math Club",
        "description": "Enhances problem-solving and analytical thinking through math challenges, puzzles, and competitions.",
        "meeting_time": "Every Friday 3:30-5:00 PM",
        "location": "8H CLassroom",
        "advisor": "Ms. Villanueva",
        "members": 16,
        "category": "Academic",
        "poster": "10.png"
    }
}


def show_club_info(e):
    selected_club = document.getElementById("club-select").value
    poster = document.getElementById("club-poster")
    info_box = document.getElementById("club-info")

    if selected_club in club_info:
        info = club_info[selected_club]

        poster.src = info["poster"]
        poster.style.display = "block"

        info_box.innerHTML = f"""
        <b>{info['name']}</b><br>
        <b>Description:</b> {info['description']}<br>
        <b>Meeting Time:</b> {info['meeting_time']}<br>
        <b>Location:</b> {info['location']}<br>
        <b>Advisor:</b> {info['advisor']}<br>
        <b>Members:</b> {info['members']}<br>
        <b>Category:</b> {info['category']}
        """
        info_box.style.display = "block"
    else:
        poster.src = "https://via.placeholder.com/600x250?text=Select+a+Club"
        info_box.innerHTML = "Please select a club to view its information."
        info_box.style.display = "block"
