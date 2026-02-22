from flask import Flask, request, jsonify, render_template_string
import random

app = Flask(__name__)

# Expanded Song Database with 60+ songs per language
SONGS = {
    "bengali": {
        "happy": [
            {"title": "Paglu", "artist": "Zubeen Garg", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Mon Majhi Re", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Moner Manush", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Hariye Jawa Din", "artist": "Nakash Aziz", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bondhu", "artist": "Arnob", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Alo", "artist": "Tahsan", "cover": "https://i.scdn.co/image/ab67616d0000b2733e4d4c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Cholo Bodle Jai", "artist": "Miles", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Dhadha Dhin", "artist": "Babul Supriyo", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Ebar Tor Mora Gange", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Pretty Song", "artist": "Papon", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Valobashi Tar Jon", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dekho Na", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "sad": [
            {"title": "Bojhena Shey Bojhena", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dure Jaowa", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Ei Meghla Dine", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Kothay Pabo Tare", "artist": "Papon", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Amar Buker Modhye", "artist": "Arnob", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tui Bolo Na", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Esho Hey", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Ektu Dekha", "artist": "Minar Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Mon Bawra", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bhalolaage Tomake", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Jibon Theke Neya", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Onno Jibon", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "romantic": [
            {"title": "Tomake Chai", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tumi Jake Bhalobasho", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Ke Tumi Jadi", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tomar Jonno", "artist": "Naseem Ali Khan", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Bondhu Chol", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Obosheshe", "artist": "Shironamhin", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Chandni Raat", "artist": "Tahsan", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Oh My Love", "artist": "Kunal Ganjawala", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Egiye De", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bhalobasa Jaak", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Shono Mon Pagol", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bhalobasha", "artist": "Mithila", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "chill": [
            {"title": "Mon Boleche", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bhalobashi Tai", "artist": "Rupankar", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Amaro Porano Jaha Chay", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Gondi", "artist": "Shironamhin", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Projjol", "artist": "Shironamhin", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Bhul", "artist": "Anupam Roy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Chol Choley Jaai", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Naam Na Jana Pakhi", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Eshe Gechi Kachakachi", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Kichhu Kichhu Kotha", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Jonmona", "artist": "Habib Wahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tumi Robe Nirobe", "artist": "Shreya Ghoshal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ]
    },
    "hindi": {
        "happy": [
            {"title": "Kesariya", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Badtameez Dil", "artist": "Benny Dayal", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Kar Gayi Chull", "artist": "Badshah", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Toh Phir Aao", "artist": "Atif Aslam", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "London Thumakda", "artist": "Sonu Nigam", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Gallan Goodiyan", "artist": "Yashita Sharma", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Nachde Ne Saare", "artist": "Sukhwinder Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Mundian To Bach Ke", "artist": "Panjabi MC", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Chaiyya Chaiyya", "artist": "Sukhwinder Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dil Chahta Hai", "artist": "Farhan Akhtar", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Disco Deewane", "artist": "Agesh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Makhna", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "sad": [
            {"title": "Tum Hi Ho", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Channa Mereya", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Tujhe Kitna Chahne Lage", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Phir Bhi Tumko Chaahunga", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bhula Dena", "artist": "Mustafa Zahid", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Hamari Adhuri Kahani", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Ae Dil Hai Mushkil", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Bekhayali", "artist": "Sachet Tandon", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Raat", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Naya Pyaar Naya Khwab", "artist": "Kumar Sanu", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tere Bina", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Khamoshi", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "romantic": [
            {"title": "Raabta", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Janam Janam", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tujh Mein Rab Dikhta Hai", "artist": "Roop Kumar Rathod", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Pee Loon", "artist": "Mohit Chauhan", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dilwale Dulhania Le Jayenge", "artist": "Lata Mangeshkar", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Pehla Nasha", "artist": "Udit Narayan", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Mere Khwabon Mein Jo Aaye", "artist": "Ravindra Jain", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Agar Tum Saath Ho", "artist": "Alka Yagnik", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Hum Dil De Chuke Sanam", "artist": "Salman Khan", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tere Bina", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Gerua", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Nazron Se Jo Utri", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "chill": [
            {"title": "Ilahi", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Iktara", "artist": "Amitabh Bhattacharya", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Phir Le Aaya Dil", "artist": "Shafqat Amanat Ali", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Jeene Laga Hoon", "artist": "Atif Aslam", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Kaise Hua", "artist": "Vishal Mishra", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Phir Se Udd Chala", "artist": "Mohit Chauhan", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Suno Na Sang", "artist": "Vishal Dadlani", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Tum Se Hi", "artist": "Pritam", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Badt Zaahir", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Khwaishein", "artist": "Arijit Singh", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dhoom Machale", "artist": "A.R. Rahman", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Kuch Kuch Hota Hai", "artist": "Udit Narayan", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ]
    },
    "english": {
        "happy": [
            {"title": "Happy", "artist": "Pharrell Williams", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Can't Stop the Feeling", "artist": "Justin Timberlake", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Shake It Off", "artist": "Taylor Swift", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Uptown Funk", "artist": "Bruno Mars", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "I Gotta Feeling", "artist": "Black Eyed Peas", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Good Time", "artist": "Owl City", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Roar", "artist": "Katy Perry", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Walking On Sunshine", "artist": "Katrina and The Waves", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Stronger", "artist": "Kanye West", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Feel Good Inc", "artist": "Gorillaz", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Dance Monkey", "artist": "Tones and I", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Blinding Lights", "artist": "The Weeknd", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "sad": [
            {"title": "Someone Like You", "artist": "Adele", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "When I Was Your Man", "artist": "Bruno Mars", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Fix You", "artist": "Coldplay", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "See You Again", "artist": "Wiz Khalifa", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Say You Won't Let Go", "artist": "James Arthur", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "The Night We Met", "artist": "Lord Huron", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Stay", "artist": "Rihanna", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Creep", "artist": "Radiohead", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Hurt", "artist": "Johnny Cash", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "My Heart Will Go On", "artist": "Celine Dion", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "All I Want", "artist": "Kodaline", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "The Sound of Silence", "artist": "Disturbed", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "romantic": [
            {"title": "Perfect", "artist": "Ed Sheeran", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Thinking Out Loud", "artist": "Ed Sheeran", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "All of Me", "artist": "John Legend", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Love Me Like You Do", "artist": "Ellie Goulding", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Just the Way You Are", "artist": "Bruno Mars", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "I Will Always Love You", "artist": "Whitney Houston", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Unchained Melody", "artist": "Righteous Brothers", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "At Last", "artist": "Etta James", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Can't Help Falling In Love", "artist": "Elvis Presley", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Say Something", "artist": "A Great Big World", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "A Thousand Years", "artist": "Christina Perri", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Way I Am", "artist": "Sam Smith", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ],
        "chill": [
            {"title": "Sunflower", "artist": "Post Malone", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Lovely", "artist": "Billie Eilish", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Watermelon Sugar", "artist": "Harry Styles", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Circles", "artist": "Post Malone", "cover": "https://i.scdn.co/image/ab67616d0000b2735c8c8e6cd6a5b48c04c4d36e"},
            {"title": "Senorita", "artist": "Shawn Mendes", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Stay With Me", "artist": "Sam Smith", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Let Her Go", "artist": "Passenger", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Sweater Weather", "artist": "The Neighbourhood", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Riptide", "artist": "Vance Joy", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Budapest", "artist": "George Ezra", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Heat Waves", "artist": "Glass Animals", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"},
            {"title": "Midnight Rain", "artist": "Taylor Swift", "cover": "https://i.scdn.co/image/ab67616d0000b273886a733567a5562b953952d6"}
        ]
    }
}

# HTML Template
HTML = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Song Recommender</title>
    <style>
        body { font-family: Arial; background: linear-gradient(135deg, #667eea, #764ba2); min-height: 100vh; display: flex; justify-content: center; align-items: center; padding: 20px; margin: 0; }
        .container { background: white; border-radius: 20px; width: 100%; max-width: 400px; overflow: hidden; box-shadow: 0 20px 60px rgba(0,0,0,0.3); }
        .header { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 20px; text-align: center; }
        .header h1 { margin: 0; font-size: 1.5rem; }
        .messages { height: 350px; overflow-y: auto; padding: 15px; }
        .msg { padding: 12px; border-radius: 12px; margin-bottom: 10px; max-width: 85%; }
        .bot { background: #f0f0f0; margin-right: auto; }
        .user { background: #667eea; color: white; margin-left: auto; }
        .song-card { background: white; border-radius: 10px; margin: 10px 0; overflow: hidden; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .song-card img { width: 100%; height: 80px; object-fit: cover; }
        .song-card .info { padding: 10px; }
        .song-card h4 { margin: 0 0 5px; color: #333; font-size: 0.9rem; }
        .song-card p { margin: 0; color: #666; font-size: 0.75rem; }
        .song-card a { display: block; background: #ff0000; color: white; text-align: center; padding: 8px; text-decoration: none; border-radius: 0 0 10px 10px; font-size: 0.8rem; }
        .input-area { padding: 15px; background: #f5f5f5; display: flex; gap: 8px; flex-wrap: wrap; }
        input, select { padding: 10px; border-radius: 8px; border: 1px solid #ddd; font-size: 0.9rem; }
        input { flex: 1; }
        button { background: #667eea; color: white; border: none; padding: 10px 20px; border-radius: 8px; cursor: pointer; font-weight: bold; }
        button:hover { background: #5568d3; }
        .moods { display: flex; gap: 5px; flex-wrap: wrap; padding: 0 15px; margin-bottom: 10px; }
        .mood-btn { padding: 5px 10px; background: #eee; border-radius: 15px; font-size: 0.7rem; cursor: pointer; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header"><h1>🎵 Song Recommender</h1></div>
        <div class="messages" id="messages">
            <div class="msg bot">Hi! Select mood & language!</div>
        </div>
        <div class="moods">
            <span class="mood-btn" onclick="setMood('happy')">😊 Happy</span>
            <span class="mood-btn" onclick="setMood('sad')">😢 Sad</span>
            <span class="mood-btn" onclick="setMood('romantic')">❤️ Romantic</span>
            <span class="mood-btn" onclick="setMood('chill')">🌙 Chill</span>
        </div>
        <div class="input-area">
            <input type="text" id="moodInput" placeholder="Enter mood...">
            <select id="langInput">
                <option value="english">English</option>
                <option value="hindi">Hindi</option>
                <option value="bengali">Bengali</option>
            </select>
            <button onclick="getSongs()">Get Songs</button>
        </div>
    </div>
    <script>
        function setMood(m) { document.getElementById('moodInput').value = m; }
        function addMsg(text, isUser) {
            var div = document.createElement('div');
            div.className = 'msg ' + (isUser ? 'user' : 'bot');
            div.innerHTML = text;
            document.getElementById('messages').appendChild(div);
            document.getElementById('messages').scrollTop = 9999;
        }
        function getSongs() {
            var mood = document.getElementById('moodInput').value.trim();
            var lang = document.getElementById('langInput').value;
            if (!mood) { alert('Enter mood!'); return; }
            addMsg('<b>' + mood + '</b> (' + lang + ')', true);
            var loading = document.createElement('div');
            loading.className = 'msg bot';
            loading.innerHTML = 'Loading...';
            loading.id = 'loading-msg';
            document.getElementById('messages').appendChild(loading);
            
            fetch('/get_songs', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({mood: mood, lang: lang})
            })
            .then(function(response) { return response.json(); })
            .then(function(data) {
                document.getElementById('loading-msg').remove();
                if (data.songs && data.songs.length) {
                    var html = '<b>Songs:</b>';
                    for (var i = 0; i < data.songs.length; i++) {
                        var s = data.songs[i];
                        html += '<div class="song-card"><img src="' + s.cover + '"><div class="info"><h4>' + (i+1) + '. ' + s.title + '</h4><p>' + s.artist + '</p></div><a href="https://www.youtube.com/results?search_query=' + s.title + '+' + s.artist + '" target="_blank">▶ YouTube</a></div>';
                    }
                    addMsg(html);
                } else {
                    addMsg('No songs found!');
                }
            })
            .catch(function(error) {
                document.getElementById('loading-msg').remove();
                addMsg('Error!');
            });
        }
    </script>
</body>
</html>'''

def get_songs(mood, lang):
    d = SONGS.get(lang, SONGS["english"])
    s = d.get(mood, d["happy"])
    random.shuffle(s)
    return s[:8]

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/get_songs", methods=["POST"])
def get_songs_api():
    data = request.get_json()
    mood = data.get("mood", "").lower()
    lang = data.get("lang", "english").lower()
    return jsonify({"songs": get_songs(mood, lang)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
