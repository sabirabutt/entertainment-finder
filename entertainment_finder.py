import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Entertainment Finder",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stSelectbox {
        margin-bottom: 1rem;
    }
    .movie-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .movie-title {
        font-size: 1.3rem;
        font-weight: bold;
        color: #1f1f1f;
        margin-bottom: 0.5rem;
    }
    .movie-info {
        color: #555;
        margin: 0.3rem 0;
    }
    .rating {
        color: #f5c518;
        font-weight: bold;
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Sample database (In production, you'd use a real database or API)
entertainment_database = {
    "Bollywood": {
        "Movies": {
            "Romantic": [
                {"title": "Dilwale Dulhania Le Jayenge", "year": 1995, "rating": 8.1, "description": "Two young Indians fall in love during a Europe trip"},
                {"title": "Jab We Met", "year": 2007, "rating": 7.9, "description": "A depressed businessman meets a lively girl on a train"},
                {"title": "Veer-Zaara", "year": 2004, "rating": 7.8, "description": "An Indian pilot falls for a Pakistani woman"},
                {"title": "Kabhi Khushi Kabhie Gham", "year": 2001, "rating": 7.4, "description": "Family drama with romance at its core"},
                {"title": "Kal Ho Naa Ho", "year": 2003, "rating": 7.9, "description": "A man helps a girl fall in love with her best friend"},
                {"title": "Mohabbatein", "year": 2000, "rating": 7.1, "description": "Love stories in a strict boarding school"},
                {"title": "Hum Dil De Chuke Sanam", "year": 1999, "rating": 7.4, "description": "A woman torn between two loves"},
                {"title": "Rockstar", "year": 2011, "rating": 7.7, "description": "A musician's journey through love and heartbreak"},
                {"title": "Ae Dil Hai Mushkil", "year": 2016, "rating": 5.8, "description": "Modern take on unrequited love"},
                {"title": "Tamasha", "year": 2015, "rating": 7.3, "description": "Two people with different personalities fall in love"}
            ],
            "Action": [
                {"title": "Pathaan", "year": 2023, "rating": 6.0, "description": "A RAW agent fights terrorists"},
                {"title": "War", "year": 2019, "rating": 6.5, "description": "Soldier vs his mentor gone rogue"},
                {"title": "Dhoom 3", "year": 2013, "rating": 5.5, "description": "Cops chase a circus performer thief"},
                {"title": "Bang Bang!", "year": 2014, "rating": 5.6, "description": "Action-packed thriller with romance"},
                {"title": "Tiger Zinda Hai", "year": 2017, "rating": 5.9, "description": "RAW agent rescues hostages"},
                {"title": "Baaghi 2", "year": 2018, "rating": 5.1, "description": "Army officer searches for missing girl"},
                {"title": "Jawan", "year": 2023, "rating": 7.0, "description": "Vigilante fights corruption"},
                {"title": "KGF Chapter 2", "year": 2022, "rating": 8.4, "description": "Rocky's rise to power continues"},
                {"title": "RRR", "year": 2022, "rating": 7.9, "description": "Two revolutionaries fight British rule"},
                {"title": "Bajrangi Bhaijaan", "year": 2015, "rating": 8.1, "description": "Man helps mute girl return home"}
            ],
            "Comedy": [
                {"title": "3 Idiots", "year": 2009, "rating": 8.4, "description": "Three engineering students navigate college life"},
                {"title": "Hera Pheri", "year": 2000, "rating": 8.2, "description": "Three men get involved in kidnapping scheme"},
                {"title": "Munna Bhai M.B.B.S.", "year": 2003, "rating": 8.1, "description": "Gangster pretends to be doctor"},
                {"title": "Andaz Apna Apna", "year": 1994, "rating": 8.2, "description": "Two men compete for heiress's love"},
                {"title": "Golmaal: Fun Unlimited", "year": 2006, "rating": 7.4, "description": "Four friends cause chaos"},
                {"title": "Chup Chup Ke", "year": 2006, "rating": 7.0, "description": "Man fakes being mute"},
                {"title": "Welcome", "year": 2007, "rating": 7.1, "description": "Man wants to marry into gangster family"},
                {"title": "Dhamaal", "year": 2007, "rating": 7.4, "description": "Four friends search for treasure"},
                {"title": "Bhool Bhulaiyaa", "year": 2007, "rating": 7.4, "description": "Comedy horror about possessed palace"},
                {"title": "PK", "year": 2014, "rating": 8.1, "description": "Alien questions religious beliefs"}
            ],
            "Thriller": [
                {"title": "Drishyam", "year": 2015, "rating": 8.2, "description": "Father protects family from murder accusation"},
                {"title": "Kahaani", "year": 2012, "rating": 8.1, "description": "Pregnant woman searches for missing husband"},
                {"title": "Andhadhun", "year": 2018, "rating": 8.2, "description": "Blind pianist witnesses murder"},
                {"title": "A Wednesday", "year": 2008, "rating": 8.1, "description": "Common man holds city hostage"},
                {"title": "Talaash", "year": 2012, "rating": 7.2, "description": "Police officer investigates mysterious death"},
                {"title": "Ugly", "year": 2013, "rating": 7.9, "description": "Search for kidnapped daughter"},
                {"title": "Ek Hasina Thi", "year": 2004, "rating": 7.5, "description": "Woman seeks revenge on lover"},
                {"title": "Special 26", "year": 2013, "rating": 8.0, "description": "Fake CBI officers pull heists"},
                {"title": "Baby", "year": 2015, "rating": 7.9, "description": "Counter-terrorism unit stops attack"},
                {"title": "Ittefaq", "year": 2017, "rating": 7.2, "description": "Murder mystery with twists"}
            ],
            "Horror": [
                {"title": "Tumbbad", "year": 2018, "rating": 8.2, "description": "Man's greed leads to cursed treasure"},
                {"title": "Stree", "year": 2018, "rating": 7.5, "description": "Ghost abducts men at night"},
                {"title": "Pari", "year": 2018, "rating": 6.6, "description": "Man discovers wife's dark secret"},
                {"title": "1920", "year": 2008, "rating": 6.4, "description": "Couple faces demonic possession"},
                {"title": "Raaz", "year": 2002, "rating": 6.6, "description": "Supernatural mystery in hill station"},
                {"title": "Bhoot", "year": 2003, "rating": 6.4, "description": "Couple haunted in apartment"},
                {"title": "Ek Thi Daayan", "year": 2013, "rating": 5.6, "description": "Magician haunted by childhood witch"},
                {"title": "Pizza", "year": 2014, "rating": 7.0, "description": "Delivery boy trapped in haunted house"},
                {"title": "Bulbbul", "year": 2020, "rating": 6.6, "description": "Child bride becomes mysterious woman"},
                {"title": "Ghost Stories", "year": 2020, "rating": 5.4, "description": "Anthology of four horror tales"}
            ],
            "Sci-Fi": [
                {"title": "Koi... Mil Gaya", "year": 2003, "rating": 7.1, "description": "Boy befriends alien"},
                {"title": "Robot", "year": 2010, "rating": 7.1, "description": "Scientist creates advanced robot"},
                {"title": "Ra.One", "year": 2011, "rating": 4.8, "description": "Video game villain comes to life"},
                {"title": "Mr. India", "year": 1987, "rating": 7.7, "description": "Man uses invisibility device"},
                {"title": "Love Story 2050", "year": 2008, "rating": 3.8, "description": "Time travel romance"},
                {"title": "Action Replayy", "year": 2010, "rating": 4.5, "description": "Son travels to past"},
                {"title": "24", "year": 2016, "rating": 7.8, "description": "Scientist invents time machine"},
                {"title": "Cargo", "year": 2020, "rating": 6.5, "description": "Demons help deceased transition"},
                {"title": "OK Jaanu", "year": 2017, "rating": 5.4, "description": "Modern relationship with tech backdrop"},
                {"title": "2.0", "year": 2018, "rating": 6.2, "description": "Robot fights cell phone threat"}
            ],
            "Motivational": [
                {"title": "Dangal", "year": 2016, "rating": 8.3, "description": "Father trains daughters in wrestling"},
                {"title": "Chak De! India", "year": 2007, "rating": 8.2, "description": "Coach leads women's hockey team"},
                {"title": "Bhaag Milkha Bhaag", "year": 2013, "rating": 8.2, "description": "Athlete's journey to Olympics"},
                {"title": "Mary Kom", "year": 2014, "rating": 6.8, "description": "Boxer's inspiring story"},
                {"title": "Sultan", "year": 2016, "rating": 7.0, "description": "Wrestler makes comeback"},
                {"title": "Pad Man", "year": 2018, "rating": 7.9, "description": "Man revolutionizes menstrual hygiene"},
                {"title": "Taare Zameen Par", "year": 2007, "rating": 8.3, "description": "Teacher helps dyslexic child"},
                {"title": "Rocket Singh", "year": 2009, "rating": 7.5, "description": "Salesman starts honest company"},
                {"title": "Guru", "year": 2007, "rating": 7.7, "description": "Village boy becomes business tycoon"},
                {"title": "Swades", "year": 2004, "rating": 8.2, "description": "NRI returns to help village"}
            ],
            "Fantasy": [
                {"title": "Brahmastra", "year": 2022, "rating": 5.6, "description": "Boy discovers fire powers"},
                {"title": "Paheli", "year": 2005, "rating": 6.6, "description": "Ghost takes husband's place"},
                {"title": "Krrish", "year": 2006, "rating": 6.4, "description": "Superhero saves the day"},
                {"title": "Makdee", "year": 2002, "rating": 7.5, "description": "Girl turned into hen by witch"},
                {"title": "Harry Baweja's Victory", "year": 2009, "rating": 2.6, "description": "Cricket with fantasy elements"},
                {"title": "Ajooba", "year": 1991, "rating": 5.2, "description": "Masked hero fights evil"},
                {"title": "Hatim", "year": 2008, "rating": 4.2, "description": "Magical adventures"},
                {"title": "Jajantaram Mamantaram", "year": 2003, "rating": 6.4, "description": "Man in land of tiny people"},
                {"title": "Alag", "year": 2006, "rating": 5.1, "description": "Boy with telekinetic powers"},
                {"title": "Drona", "year": 2008, "rating": 3.7, "description": "Man discovers warrior destiny"}
            ]
        },
        "Dramas": {
            "Romantic": [
        {"title": "Yeh Rishta Kya Kehlata Hai", "year": 2009, "rating": 5.2, "description": "Long-running family drama"},
        {"title": "Iss Pyaar Ko Kya Naam Doon", "year": 2011, "rating": 8.1, "description": "Enemies to lovers story"},
        {"title": "Kumkum Bhagya", "year": 2014, "rating": 4.8, "description": "Sisters' love lives"},
        {"title": "Qubool Hai", "year": 2012, "rating": 7.4, "description": "Muslim family romance"},
        {"title": "Bade Achhe Lagte Hain", "year": 2011, "rating": 7.6, "description": "Late marriage love story"},
        {"title": "Madhubala", "year": 2012, "rating": 7.8, "description": "Film star's daughter romance"},
        {"title": "Dil Mil Gaye", "year": 2007, "rating": 7.5, "description": "Medical interns romance"},
        {"title": "Pavitra Rishta", "year": 2009, "rating": 6.8, "description": "Auto driver's love story"},
        {"title": "Kasautii Zindagii Kay", "year": 2001, "rating": 7.9, "description": "Classic love triangle"},
        {"title": "Kahin To Hoga", "year": 2003, "rating": 7.4, "description": "Arranged marriage drama"}
            ],
    "Action": [
        {"title": "CID", "year": 1998, "rating": 7.8, "description": "Crime investigation team"},
        {"title": "Arjun", "year": 2012, "rating": 7.2, "description": "ETF officer fights crime"},
        {"title": "24", "year": 2013, "rating": 8.4, "description": "Indian adaptation of 24"},
        {"title": "Singham", "year": 2014, "rating": 5.8, "description": "Honest cop drama series"},
        {"title": "Encounter", "year": 2002, "rating": 6.9, "description": "Special police unit"},
        {"title": "Commander", "year": 2014, "rating": 6.5, "description": "Elite commando unit"},
        {"title": "Code Red", "year": 2015, "rating": 6.2, "description": "Emergency medical thriller"},
        {"title": "P.O.W. Bandi Yuddh Ke", "year": 2016, "rating": 7.8, "description": "War prisoners return home"},
        {"title": "Special Squad", "year": 2021, "rating": 6.4, "description": "Elite police force"},
        {"title": "Chakravartin Ashoka Samrat", "year": 2015, "rating": 7.6, "description": "Emperor Ashoka's journey"}
            ],
    "Comedy": [
        {"title": "Taarak Mehta Ka Ooltah Chashmah", "year": 2008, "rating": 8.3, "description": "Society residents' daily life"},
        {"title": "Khichdi", "year": 2002, "rating": 8.6, "description": "Quirky Gujarati family"},
        {"title": "Sarabhai vs Sarabhai", "year": 2004, "rating": 9.1, "description": "Upper-class family comedy"},
        {"title": "Office Office", "year": 2001, "rating": 8.8, "description": "Common man vs bureaucracy"},
        {"title": "FIR", "year": 2006, "rating": 7.4, "description": "Police station comedy"},
        {"title": "May I Come In Madam?", "year": 2016, "rating": 6.8, "description": "Man fantasizes about boss"},
        {"title": "Bhabiji Ghar Par Hain", "year": 2015, "rating": 7.5, "description": "Neighbors covet each other's wives"},
        {"title": "The Kapil Sharma Show", "year": 2016, "rating": 7.1, "description": "Comedy talk show"},
        {"title": "Comedy Nights with Kapil", "year": 2013, "rating": 8.2, "description": "Stand-up comedy show"},
        {"title": "Yam Hain Hum", "year": 2014, "rating": 6.3, "description": "Yamraj on Earth comedy"}
            ],
    "Thriller": [
        {"title": "Aarya", "year": 2020, "rating": 7.9, "description": "Woman protects family from drug cartel"},
        {"title": "Hostages", "year": 2019, "rating": 7.5, "description": "Surgeon's family held hostage"},
        {"title": "Sacred Games", "year": 2018, "rating": 8.6, "description": "Police officer prevents city attack"},
        {"title": "Breathe", "year": 2018, "rating": 8.3, "description": "Father fights for son's life"},
        {"title": "The Family Man", "year": 2019, "rating": 8.7, "description": "Secret agent balances work and family"},
        {"title": "Asur", "year": 2020, "rating": 8.4, "description": "Serial killer with mythological angle"},
        {"title": "Paatal Lok", "year": 2020, "rating": 7.9, "description": "Cop investigates assassination attempt"},
        {"title": "Criminal Justice", "year": 2019, "rating": 8.1, "description": "Man accused of murder"},
        {"title": "Delhi Crime", "year": 2019, "rating": 8.5, "description": "Investigation of brutal crime"},
        {"title": "Special Ops", "year": 2020, "rating": 8.3, "description": "RAW agent hunts terrorist"}
            ],
    "Horror": [
        {"title": "Aahat", "year": 1995, "rating": 7.8, "description": "Horror anthology series"},
        {"title": "Ssshhhh...Phir Koi Hai", "year": 2001, "rating": 7.5, "description": "Supernatural horror stories"},
        {"title": "Vikraal Aur Gabraal", "year": 1997, "rating": 7.2, "description": "Ghost hunters series"},
        {"title": "Fear Files", "year": 2012, "rating": 6.8, "description": "Real horror stories"},
        {"title": "Nazar", "year": 2018, "rating": 6.5, "description": "Evil eye supernatural drama"},
        {"title": "Qayamat Ki Raat", "year": 2018, "rating": 5.9, "description": "Tantric versus family"},
        {"title": "Zee Horror Show", "year": 1993, "rating": 8.1, "description": "Classic horror anthology"},
        {"title": "Raaz Pichhle Janam Ka", "year": 2009, "rating": 6.4, "description": "Past life mysteries"},
        {"title": "Divya Drishti", "year": 2019, "rating": 5.7, "description": "Sisters with supernatural powers"},
        {"title": "Kawach", "year": 2016, "rating": 6.2, "description": "Protection against evil spirits"}
            ],
    "Sci-Fi": [
        {"title": "Shaktimaan", "year": 1997, "rating": 8.3, "description": "Indian superhero series"},
        {"title": "Captain Vyom", "year": 1998, "rating": 7.6, "description": "Space adventure in 2123"},
        {"title": "Baalveer", "year": 2012, "rating": 6.8, "description": "Child superhero from fairyland"},
        {"title": "Karma", "year": 2004, "rating": 7.1, "description": "Time manipulation series"},
        {"title": "Guldasta", "year": 2008, "rating": 6.5, "description": "Sci-fi anthology"},
        {"title": "Karishma Kaa Karishma", "year": 2003, "rating": 7.4, "description": "Robot daughter in family"},
        {"title": "Son Pari", "year": 2000, "rating": 7.7, "description": "Fairy helps boy"},
        {"title": "Hero Bhakti Hi Shakti Hai", "year": 2005, "rating": 6.3, "description": "Teen with superpowers"},
        {"title": "Hatim", "year": 2003, "rating": 7.8, "description": "Magical adventures"},
        {"title": "Chandrakanta", "year": 2017, "rating": 6.9, "description": "Fantasy kingdom drama"}
            ],
    "Motivational": [
        {"title": "Udaan", "year": 2014, "rating": 7.6, "description": "Girl overcomes poverty"},
        {"title": "Balika Vadhu", "year": 2008, "rating": 6.9, "description": "Child bride fights tradition"},
        {"title": "Ek Nayi Pehchaan", "year": 2013, "rating": 7.2, "description": "Middle-aged woman's journey"},
        {"title": "Kuch Rang Pyar Ke Aise Bhi", "year": 2016, "rating": 8.1, "description": "Modern relationships"},
        {"title": "Satyamev Jayate", "year": 2012, "rating": 9.2, "description": "Social issues talk show"},
        {"title": "Swabhimaan", "year": 1995, "rating": 8.4, "description": "Two sisters' struggles"},
        {"title": "Gul Gulshan Gulfaam", "year": 1987, "rating": 7.8, "description": "Three sisters overcome odds"},
        {"title": "Siya Ke Ram", "year": 2015, "rating": 7.9, "description": "Ramayana retelling"},
        {"title": "Buddha", "year": 2013, "rating": 7.7, "description": "Life of Buddha"},
        {"title": "Chandragupta Maurya", "year": 2011, "rating": 7.5, "description": "Emperor's rise"}
            ],
    "Fantasy": [
        {"title": "Naagin", "year": 2015, "rating": 6.4, "description": "Shape-shifting serpent woman"},
        {"title": "Chandrakanta", "year": 1994, "rating": 8.2, "description": "Classic fantasy romance"},
        {"title": "Hatim", "year": 2003, "rating": 7.8, "description": "Magical quest adventures"},
        {"title": "Shani", "year": 2016, "rating": 7.3, "description": "Mythological Lord Shani"},
        {"title": "Devon Ke Dev...Mahadev", "year": 2011, "rating": 8.6, "description": "Lord Shiva's story"},
        {"title": "Mahabharat", "year": 2013, "rating": 8.9, "description": "Epic Mahabharat retelling"},
        {"title": "Ramayan", "year": 1987, "rating": 9.4, "description": "Classic Ramayana series"},
        {"title": "Vishnu Puran", "year": 2000, "rating": 8.1, "description": "Lord Vishnu's avatars"},
        {"title": "Jai Hanuman", "year": 1997, "rating": 7.4, "description": "Lord Hanuman's tales"},
        {"title": "Vighnaharta Ganesh", "year": 2017, "rating": 7.2, "description": "Lord Ganesha stories"}
            ]
        }  
    },
    "Hollywood": {
        "Movies": {
            "Romantic": [
                {"title": "The Notebook", "year": 2004, "rating": 7.8, "description": "Elderly man reads love story to dementia patient"},
                {"title": "Titanic", "year": 1997, "rating": 7.9, "description": "Romance on doomed ship"},
                {"title": "La La Land", "year": 2016, "rating": 8.0, "description": "Jazz musician and actress fall in love"},
                {"title": "Pride and Prejudice", "year": 2005, "rating": 7.8, "description": "Classic Jane Austen adaptation"},
                {"title": "Before Sunrise", "year": 1995, "rating": 8.1, "description": "Strangers spend night in Vienna"},
                {"title": "500 Days of Summer", "year": 2009, "rating": 7.7, "description": "Non-linear love story"},
                {"title": "Eternal Sunshine", "year": 2004, "rating": 8.3, "description": "Couple erases memories of each other"},
                {"title": "Crazy, Stupid, Love", "year": 2011, "rating": 7.4, "description": "Man learns to date again"},
                {"title": "About Time", "year": 2013, "rating": 7.8, "description": "Man can time travel"},
                {"title": "Silver Linings Playbook", "year": 2012, "rating": 7.7, "description": "Two troubled people help each other"}
            ],
            "Action": [
                {"title": "The Dark Knight", "year": 2008, "rating": 9.0, "description": "Batman battles Joker"},
                {"title": "Mad Max: Fury Road", "year": 2015, "rating": 8.1, "description": "Post-apocalyptic chase"},
                {"title": "John Wick", "year": 2014, "rating": 7.4, "description": "Assassin seeks revenge"},
                {"title": "Mission: Impossible", "year": 1996, "rating": 7.2, "description": "Spy framed for murders"},
                {"title": "The Matrix", "year": 1999, "rating": 8.7, "description": "Hacker discovers reality is simulation"},
                {"title": "Die Hard", "year": 1988, "rating": 8.2, "description": "Cop battles terrorists in building"},
                {"title": "Gladiator", "year": 2000, "rating": 8.5, "description": "Roman general seeks revenge"},
                {"title": "The Bourne Identity", "year": 2002, "rating": 7.9, "description": "Amnesiac discovers he's assassin"},
                {"title": "Inception", "year": 2010, "rating": 8.8, "description": "Thieves steal secrets from dreams"},
                {"title": "Avengers: Endgame", "year": 2019, "rating": 8.4, "description": "Heroes fight Thanos"}
            ],
            "Comedy": [
                {"title": "The Hangover", "year": 2009, "rating": 7.7, "description": "Friends search for missing groom"},
                {"title": "Superbad", "year": 2007, "rating": 7.6, "description": "Teens try to buy alcohol"},
                {"title": "Bridesmaids", "year": 2011, "rating": 6.8, "description": "Bridesmaid's life falls apart"},
                {"title": "Anchorman", "year": 2004, "rating": 7.1, "description": "1970s newsroom comedy"},
                {"title": "Step Brothers", "year": 2008, "rating": 6.9, "description": "Adult stepbrothers forced to live together"},
                {"title": "21 Jump Street", "year": 2012, "rating": 7.2, "description": "Cops go undercover in high school"},
                {"title": "Tropic Thunder", "year": 2008, "rating": 7.1, "description": "Actors think fake war is real"},
                {"title": "Dumb and Dumber", "year": 1994, "rating": 7.3, "description": "Two dim-witted friends road trip"},
                {"title": "Groundhog Day", "year": 1993, "rating": 8.0, "description": "Man relives same day"},
                {"title": "The Grand Budapest Hotel", "year": 2014, "rating": 8.1, "description": "Concierge framed for murder"}
            ],
            "Thriller": [
                {"title": "Se7en", "year": 1995, "rating": 8.6, "description": "Detectives hunt serial killer"},
                {"title": "The Silence of the Lambs", "year": 1991, "rating": 8.6, "description": "FBI trainee seeks cannibal's help"},
                {"title": "Shutter Island", "year": 2010, "rating": 8.2, "description": "Marshal investigates asylum"},
                {"title": "Gone Girl", "year": 2014, "rating": 8.1, "description": "Wife disappears on anniversary"},
                {"title": "The Sixth Sense", "year": 1999, "rating": 8.2, "description": "Boy sees dead people"},
                {"title": "Zodiac", "year": 2007, "rating": 7.7, "description": "Cartoonist obsessed with serial killer"},
                {"title": "Prisoners", "year": 2013, "rating": 8.1, "description": "Father searches for kidnapped daughter"},
                {"title": "The Prestige", "year": 2006, "rating": 8.5, "description": "Rival magicians compete"},
                {"title": "Memento", "year": 2000, "rating": 8.4, "description": "Man with no memory hunts killer"},
                {"title": "No Country for Old Men", "year": 2007, "rating": 8.2, "description": "Man finds drug money"}
            ],
            "Horror": [
                {"title": "The Shining", "year": 1980, "rating": 8.4, "description": "Family caretakes haunted hotel"},
                {"title": "Get Out", "year": 2017, "rating": 7.7, "description": "Black man visits girlfriend's family"},
                {"title": "A Quiet Place", "year": 2018, "rating": 7.5, "description": "Family survives in silence"},
                {"title": "Hereditary", "year": 2018, "rating": 7.3, "description": "Family haunted after death"},
                {"title": "The Conjuring", "year": 2013, "rating": 7.5, "description": "Paranormal investigators help family"},
                {"title": "It", "year": 2017, "rating": 7.3, "description": "Kids battle evil clown"},
                {"title": "The Exorcist", "year": 1973, "rating": 8.1, "description": "Girl possessed by demon"},
                {"title": "Sinister", "year": 2012, "rating": 6.8, "description": "Writer finds disturbing films"},
                {"title": "The Ring", "year": 2002, "rating": 7.1, "description": "Cursed videotape kills viewers"},
                {"title": "The Witch", "year": 2015, "rating": 7.0, "description": "Family terrorized in 1630s"}
            ],
            "Sci-Fi": [
                {"title": "Interstellar", "year": 2014, "rating": 8.7, "description": "Astronauts search for new home"},
                {"title": "Blade Runner 2049", "year": 2017, "rating": 8.0, "description": "Officer uncovers secret"},
                {"title": "The Martian", "year": 2015, "rating": 8.0, "description": "Astronaut stranded on Mars"},
                {"title": "Arrival", "year": 2016, "rating": 7.9, "description": "Linguist communicates with aliens"},
                {"title": "Ex Machina", "year": 2014, "rating": 7.7, "description": "Programmer tests AI"},
                {"title": "Minority Report", "year": 2002, "rating": 7.6, "description": "Future police predict crimes"},
                {"title": "District 9", "year": 2009, "rating": 7.9, "description": "Aliens live in slum"},
                {"title": "Looper", "year": 2012, "rating": 7.4, "description": "Assassin kills time travelers"},
                {"title": "Edge of Tomorrow", "year": 2014, "rating": 7.9, "description": "Soldier relives battle"},
                {"title": "Dune", "year": 2021, "rating": 8.0, "description": "Noble family controls desert planet"}
            ],
            "Motivational": [
                {"title": "The Pursuit of Happyness", "year": 2006, "rating": 8.0, "description": "Homeless salesman becomes stockbroker"},
                {"title": "Rocky", "year": 1976, "rating": 8.1, "description": "Boxer gets title shot"},
                {"title": "The Blind Side", "year": 2009, "rating": 7.6, "description": "Family adopts homeless teen"},
                {"title": "Rudy", "year": 1993, "rating": 7.5, "description": "Small player dreams of Notre Dame"},
                {"title": "Remember the Titans", "year": 2000, "rating": 7.8, "description": "Integrated football team unites"},
                {"title": "Hidden Figures", "year": 2016, "rating": 7.8, "description": "Black women help NASA"},
                {"title": "Erin Brockovich", "year": 2000, "rating": 7.4, "description": "Woman fights pollution case"},
                {"title": "A Beautiful Mind", "year": 2001, "rating": 8.2, "description": "Mathematician battles schizophrenia"},
                {"title": "Coach Carter", "year": 2005, "rating": 7.3, "description": "Coach emphasizes education"},
                {"title": "October Sky", "year": 1999, "rating": 7.8, "description": "Coal miner's son builds rockets"}
            ],
            "Fantasy": [
                {"title": "The Lord of the Rings", "year": 2001, "rating": 8.9, "description": "Quest to destroy evil ring"},
                {"title": "Harry Potter", "year": 2001, "rating": 7.6, "description": "Boy wizard attends magic school"},
                {"title": "Pan's Labyrinth", "year": 2006, "rating": 8.2, "description": "Girl escapes to fantasy world"},
                {"title": "The Chronicles of Narnia", "year": 2005, "rating": 6.9, "description": "Kids enter magical wardrobe"},
                {"title": "Stardust", "year": 2007, "rating": 7.6, "description": "Man chases fallen star"},
                {"title": "Big Fish", "year": 2003, "rating": 8.0, "description": "Son hears father's tall tales"},
                {"title": "Edward Scissorhands", "year": 1990, "rating": 7.9, "description": "Artificial man with scissor hands"},
                {"title": "The Princess Bride", "year": 1987, "rating": 8.0, "description": "Fairy tale adventure"},
                {"title": "Willow", "year": 1988, "rating": 7.2, "description": "Dwarf protects special baby"},
                {"title": "The NeverEnding Story", "year": 1984, "rating": 7.3, "description": "Boy reads magical book"}
            ]
        },
        "Dramas": {
    "Romantic": [
        {"title": "Bridgerton", "year": 2020, "rating": 7.3, "description": "Regency-era romance and scandal"},
        {"title": "Outlander", "year": 2014, "rating": 8.4, "description": "Time-traveling romance"},
        {"title": "The Crown", "year": 2016, "rating": 8.6, "description": "Queen Elizabeth II's reign"},
        {"title": "Normal People", "year": 2020, "rating": 8.5, "description": "Irish teens' on-off relationship"},
        {"title": "This Is Us", "year": 2016, "rating": 8.7, "description": "Family across generations"},
        {"title": "Virgin River", "year": 2019, "rating": 7.4, "description": "Nurse finds love in small town"},
        {"title": "Emily in Paris", "year": 2020, "rating": 6.8, "description": "American in Paris"},
        {"title": "Gilmore Girls", "year": 2000, "rating": 8.2, "description": "Mother-daughter relationship"},
        {"title": "Gossip Girl", "year": 2007, "rating": 7.4, "description": "Manhattan elite teens"},
        {"title": "Jane the Virgin", "year": 2014, "rating": 7.9, "description": "Virgin accidentally inseminated"}
    ],
    "Action": [
        {"title": "24", "year": 2001, "rating": 8.4, "description": "Counter-terrorist agent"},
        {"title": "Prison Break", "year": 2005, "rating": 8.3, "description": "Brother breaks sibling from prison"},
        {"title": "The Walking Dead", "year": 2010, "rating": 8.2, "description": "Zombie apocalypse survival"},
        {"title": "Strike Back", "year": 2010, "rating": 8.1, "description": "Special ops missions"},
        {"title": "Banshee", "year": 2013, "rating": 8.4, "description": "Ex-con assumes sheriff identity"},
        {"title": "Reacher", "year": 2022, "rating": 8.1, "description": "Ex-military policeman investigates"},
        {"title": "Jack Ryan", "year": 2018, "rating": 8.0, "description": "CIA analyst in field"},
        {"title": "The Punisher", "year": 2017, "rating": 8.5, "description": "Vigilante seeks revenge"},
        {"title": "Hanna", "year": 2019, "rating": 7.5, "description": "Teen assassin on the run"},
        {"title": "Warrior", "year": 2019, "rating": 8.4, "description": "Martial artist in Chinatown wars"}
    ],
    "Comedy": [
        {"title": "Friends", "year": 1994, "rating": 8.9, "description": "Six friends in New York"},
        {"title": "The Office", "year": 2005, "rating": 9.0, "description": "Mockumentary of office life"},
        {"title": "Parks and Recreation", "year": 2009, "rating": 8.6, "description": "Parks department antics"},
        {"title": "Brooklyn Nine-Nine", "year": 2013, "rating": 8.4, "description": "Detective squad comedy"},
        {"title": "Modern Family", "year": 2009, "rating": 8.5, "description": "Three diverse families"},
        {"title": "The Big Bang Theory", "year": 2007, "rating": 8.1, "description": "Nerdy physicists"},
        {"title": "Schitt's Creek", "year": 2015, "rating": 8.5, "description": "Rich family loses everything"},
        {"title": "Arrested Development", "year": 2003, "rating": 8.7, "description": "Dysfunctional wealthy family"},
        {"title": "Community", "year": 2009, "rating": 8.5, "description": "Community college study group"},
        {"title": "New Girl", "year": 2011, "rating": 7.7, "description": "Quirky girl moves with three guys"}
    ],
    "Thriller": [
        {"title": "Breaking Bad", "year": 2008, "rating": 9.5, "description": "Teacher becomes meth cook"},
        {"title": "Stranger Things", "year": 2016, "rating": 8.7, "description": "Kids battle supernatural forces"},
        {"title": "Mindhunter", "year": 2017, "rating": 8.6, "description": "FBI agents interview serial killers"},
        {"title": "True Detective", "year": 2014, "rating": 8.9, "description": "Detectives solve dark crimes"},
        {"title": "Ozark", "year": 2017, "rating": 8.5, "description": "Family launders cartel money"},
        {"title": "Better Call Saul", "year": 2015, "rating": 9.0, "description": "Lawyer becomes criminal"},
        {"title": "The Sinner", "year": 2017, "rating": 7.9, "description": "Detective investigates disturbing crimes"},
        {"title": "Dexter", "year": 2006, "rating": 8.6, "description": "Forensic expert is serial killer"},
        {"title": "Fargo", "year": 2014, "rating": 8.9, "description": "Anthology of Midwest crimes"},
        {"title": "The Blacklist", "year": 2013, "rating": 8.0, "description": "Criminal helps FBI"}
    ],
    "Horror": [
        {"title": "The Walking Dead", "year": 2010, "rating": 8.2, "description": "Zombie apocalypse"},
        {"title": "American Horror Story", "year": 2011, "rating": 8.0, "description": "Horror anthology series"},
        {"title": "The Haunting of Hill House", "year": 2018, "rating": 8.6, "description": "Family haunted by past"},
        {"title": "Penny Dreadful", "year": 2014, "rating": 8.2, "description": "Gothic horror characters"},
        {"title": "Supernatural", "year": 2005, "rating": 8.4, "description": "Brothers hunt monsters"},
        {"title": "The Terror", "year": 2018, "rating": 7.9, "description": "Arctic expedition horror"},
        {"title": "Bates Motel", "year": 2013, "rating": 8.2, "description": "Norman Bates origin story"},
        {"title": "Evil", "year": 2019, "rating": 7.7, "description": "Psychologist investigates demonic"},
        {"title": "The Strain", "year": 2014, "rating": 7.3, "description": "Vampire virus outbreak"},
        {"title": "From", "year": 2022, "rating": 7.7, "description": "Town traps visitors at night"}
    ],
    "Sci-Fi": [
        {"title": "Westworld", "year": 2016, "rating": 8.5, "description": "Android theme park"},
        {"title": "Black Mirror", "year": 2011, "rating": 8.7, "description": "Dark tech anthology"},
        {"title": "The Expanse", "year": 2015, "rating": 8.5, "description": "Humanity colonizes solar system"},
        {"title": "Doctor Who", "year": 2005, "rating": 8.6, "description": "Time-traveling alien"},
        {"title": "Star Trek: Discovery", "year": 2017, "rating": 7.0, "description": "Starfleet adventures"},
        {"title": "Altered Carbon", "year": 2018, "rating": 7.9, "description": "Consciousness transfer future"},
        {"title": "The Mandalorian", "year": 2019, "rating": 8.7, "description": "Bounty hunter in Star Wars"},
        {"title": "Lost in Space", "year": 2018, "rating": 7.3, "description": "Family stranded in space"},
        {"title": "Foundation", "year": 2021, "rating": 7.3, "description": "Galactic empire collapse"},
        {"title": "Severance", "year": 2022, "rating": 8.7, "description": "Work-life memories separated"}
    ],
    "Motivational": [
        {"title": "Friday Night Lights", "year": 2006, "rating": 8.6, "description": "Small-town football team"},
        {"title": "Ted Lasso", "year": 2020, "rating": 8.8, "description": "American coach in England"},
        {"title": "The Pursuit of Love", "year": 2021, "rating": 7.1, "description": "Women seeking happiness"},
        {"title": "Queer Eye", "year": 2018, "rating": 8.5, "description": "Fab Five makeover show"},
        {"title": "Chef's Table", "year": 2015, "rating": 8.5, "description": "World-class chefs' journeys"},
        {"title": "The Last Dance", "year": 2020, "rating": 9.1, "description": "Michael Jordan documentary"},
        {"title": "Becoming", "year": 2020, "rating": 7.8, "description": "Michelle Obama's journey"},
        {"title": "Abstract", "year": 2017, "rating": 8.3, "description": "Art and design series"},
        {"title": "The Kindness Diaries", "year": 2017, "rating": 8.4, "description": "Traveler relies on kindness"},
        {"title": "Salt Fat Acid Heat", "year": 2018, "rating": 7.8, "description": "Cooking fundamentals"}
    ],
    "Fantasy": [
        {"title": "Game of Thrones", "year": 2011, "rating": 9.2, "description": "Houses battle for iron throne"},
        {"title": "The Witcher", "year": 2019, "rating": 8.0, "description": "Monster hunter's destiny"},
        {"title": "Shadow and Bone", "year": 2021, "rating": 7.6, "description": "Orphan discovers magical power"},
        {"title": "The Wheel of Time", "year": 2021, "rating": 7.1, "description": "Young people prophesied"},
        {"title": "His Dark Materials", "year": 2019, "rating": 7.8, "description": "Girl in parallel universes"},
        {"title": "The Magicians", "year": 2015, "rating": 7.6, "description": "Magic university students"},
        {"title": "Once Upon a Time", "year": 2011, "rating": 7.7, "description": "Fairy tale characters in real world"},
        {"title": "Carnival Row", "year": 2019, "rating": 7.7, "description": "Fantasy creatures in Victorian city"},
        {"title": "Good Omens", "year": 2019, "rating": 8.1, "description": "Angel and demon prevent apocalypse"},
        {"title": "The Sandman", "year": 2022, "rating": 7.7, "description": "Lord of Dreams"}
           ]
        }
    },
    "Korean": {
        "Movies": {
            "Romantic": [
                {"title": "Architecture 101", "year": 2012, "rating": 7.3, "description": "First love reunion after 15 years"},
                {"title": "A Moment to Remember", "year": 2004, "rating": 8.2, "description": "Woman develops Alzheimer's"},
                {"title": "My Sassy Girl", "year": 2001, "rating": 8.0, "description": "Man meets unpredictable girl"},
                {"title": "Always", "year": 2011, "rating": 7.7, "description": "Ex-boxer and blind girl"},
                {"title": "The Classic", "year": 2003, "rating": 7.8, "description": "Mother's past love story"},
                {"title": "Il Mare", "year": 2000, "rating": 7.5, "description": "Lovers from different times"},
                {"title": "Tune in for Love", "year": 2019, "rating": 7.4, "description": "Couple meets through radio"},
                {"title": "Spellbound", "year": 2011, "rating": 7.0, "description": "Magician and woman who sees ghosts"},
                {"title": "Love 911", "year": 2012, "rating": 6.5, "description": "Doctor and firefighter romance"},
                {"title": "Be With You", "year": 2018, "rating": 7.7, "description": "Dead wife returns for rainy season"}
            ],
            "Action": [
                {"title": "The Man from Nowhere", "year": 2010, "rating": 7.8, "description": "Pawnshop owner rescues girl"},
                {"title": "Oldboy", "year": 2003, "rating": 8.3, "description": "Man imprisoned for 15 years seeks revenge"},
                {"title": "The Raid", "year": 2011, "rating": 7.6, "description": "SWAT team trapped in building"},
                {"title": "Train to Busan", "year": 2016, "rating": 7.6, "description": "Zombie outbreak on train"},
                {"title": "I Saw the Devil", "year": 2010, "rating": 7.8, "description": "Agent hunts serial killer"},
                {"title": "The Chaser", "year": 2008, "rating": 7.9, "description": "Pimp tracks serial killer"},
                {"title": "A Bittersweet Life", "year": 2005, "rating": 7.5, "description": "Gangster betrays boss"},
                {"title": "The Villainess", "year": 2017, "rating": 6.6, "description": "Female assassin seeks revenge"},
                {"title": "The Roundup", "year": 2022, "rating": 7.0, "description": "Detective fights Korean criminals abroad"},
                {"title": "Ashfall", "year": 2019, "rating": 6.2, "description": "Team prevents volcanic disaster"},
                {"title": "Steel Rain", "year": 2017, "rating": 7.1, "description": "North Korean coup threat"}
            ],
            "Comedy": [
                {"title": "Extreme Job", "year": 2019, "rating": 7.0, "description": "Cops run fried chicken shop"},
                {"title": "Miracle in Cell No. 7", "year": 2013, "rating": 8.2, "description": "Mentally disabled man wrongly imprisoned"},
                {"title": "Miss Granny", "year": 2014, "rating": 7.2, "description": "70-year-old becomes young again"},
                {"title": "Sunny", "year": 2011, "rating": 7.8, "description": "Friends reunite after 25 years"},
                {"title": "Welcome to Dongmakgol", "year": 2005, "rating": 7.7, "description": "War comedy in isolated village"},
                {"title": "The Good, The Bad, The Weird", "year": 2008, "rating": 7.2, "description": "Western-style adventure comedy"},
                {"title": "200 Pounds Beauty", "year": 2006, "rating": 6.7, "description": "Singer gets plastic surgery"},
                {"title": "Sex is Zero", "year": 2002, "rating": 6.5, "description": "College student comedy"},
                {"title": "Scandal Makers", "year": 2008, "rating": 7.2, "description": "Radio host meets alleged daughter"},
                {"title": "Kim's Video", "year": 2023, "rating": 7.0, "description": "Documentary comedy about video store"}
            ],
            "Thriller": [
                {"title": "Parasite", "year": 2019, "rating": 8.5, "description": "Poor family infiltrates rich household"},
                {"title": "Memories of Murder", "year": 2003, "rating": 8.1, "description": "Hunt for serial killer"},
                {"title": "The Handmaiden", "year": 2016, "rating": 8.1, "description": "Con artist and lady's maid"},
                {"title": "Mother", "year": 2009, "rating": 7.8, "description": "Mother proves son's innocence"},
                {"title": "The Wailing", "year": 2016, "rating": 7.4, "description": "Officer investigates mysterious deaths"},
                {"title": "Burning", "year": 2018, "rating": 7.5, "description": "Man suspects friend of murder"},
                {"title": "Forgotten", "year": 2017, "rating": 7.4, "description": "Brother returns with amnesia"},
                {"title": "The Call", "year": 2020, "rating": 7.1, "description": "Phone connects two timelines"},
                {"title": "Night in Paradise", "year": 2020, "rating": 6.8, "description": "Gangster flees to Jeju Island"},
                {"title": "Collector", "year": 2016, "rating": 6.6, "description": "Debt collector solves crimes"}
            ],
            "Horror": [
                {"title": "The Wailing", "year": 2016, "rating": 7.4, "description": "Supernatural horror in village"},
                {"title": "A Tale of Two Sisters", "year": 2003, "rating": 7.1, "description": "Sisters return to haunted home"},
                {"title": "Train to Busan", "year": 2016, "rating": 7.6, "description": "Zombie apocalypse on train"},
                {"title": "The Mimic", "year": 2017, "rating": 5.6, "description": "Creature imitates voices"},
                {"title": "Gonjiam: Haunted Asylum", "year": 2018, "rating": 6.4, "description": "Horror crew explores asylum"},
                {"title": "The Medium", "year": 2021, "rating": 6.5, "description": "Documentary crew films possession"},
                {"title": "The Closet", "year": 2020, "rating": 5.7, "description": "Father fights demon from closet"},
                {"title": "Phone", "year": 2002, "rating": 6.2, "description": "Haunted phone number"},
                {"title": "Whispering Corridors", "year": 1998, "rating": 6.0, "description": "Ghost in girls' school"},
                {"title": "The Priests", "year": 2015, "rating": 6.3, "description": "Priests perform exorcism"}
            ],
            "Sci-Fi": [
                {"title": "Space Sweepers", "year": 2021, "rating": 6.5, "description": "Space junk collectors find robot"},
                {"title": "Jung_E", "year": 2023, "rating": 5.5, "description": "AI mercenary in future war"},
                {"title": "Seobok", "year": 2021, "rating": 6.1, "description": "First human clone"},
                {"title": "Alienoid", "year": 2022, "rating": 6.2, "description": "Time travel and aliens"},
                {"title": "Snowpiercer", "year": 2013, "rating": 7.1, "description": "Class war on perpetual train"},
                {"title": "Natural City", "year": 2003, "rating": 5.7, "description": "Blade Runner-style future"},
                {"title": "Fabricated City", "year": 2017, "rating": 6.9, "description": "Gamer framed for murder"},
                {"title": "Doomsday Book", "year": 2012, "rating": 5.9, "description": "Sci-fi anthology"},
                {"title": "The Satellite Girl", "year": 2014, "rating": 6.6, "description": "Satellite becomes girl"},
                {"title": "11 A.M.", "year": 2013, "rating": 5.6, "description": "Time loop science fiction"}
            ],
            "Motivational": [
                {"title": "Ode to My Father", "year": 2014, "rating": 7.8, "description": "Man's sacrifices for family"},
                {"title": "Champion", "year": 2018, "rating": 7.0, "description": "Underdog arm wrestler"},
                {"title": "Cart", "year": 2014, "rating": 6.9, "description": "Workers fight for rights"},
                {"title": "Marathon", "year": 2005, "rating": 7.8, "description": "Autistic boy runs marathon"},
                {"title": "A Taxi Driver", "year": 2017, "rating": 7.9, "description": "Driver helps journalist in uprising"},
                {"title": "Swing Kids", "year": 2018, "rating": 7.4, "description": "POWs form tap dance team"},
                {"title": "Life is Beautiful", "year": 2022, "rating": 6.7, "description": "Musician helps kids"},
                {"title": "Beyond the Clouds", "year": 2014, "rating": 6.5, "description": "Woman overcomes disability"},
                {"title": "Keys to the Heart", "year": 2018, "rating": 7.5, "description": "Boxer reunites with family"},
                {"title": "Dream", "year": 2023, "rating": 6.6, "description": "Homeless soccer team"}
            ],
            "Fantasy": [
                {"title": "Along with the Gods", "year": 2017, "rating": 7.2, "description": "Dead man faces trials"},
                {"title": "Okja", "year": 2017, "rating": 7.3, "description": "Girl saves super pig"},
                {"title": "The Tower", "year": 2012, "rating": 6.5, "description": "Fire in luxury building"},
                {"title": "Metamorphosis", "year": 2019, "rating": 5.9, "description": "Demon possesses family"},
                {"title": "Hansel & Gretel", "year": 2007, "rating": 6.6, "description": "Man trapped in fairy tale"},
                {"title": "The Priests", "year": 2015, "rating": 6.3, "description": "Exorcism in modern Korea"},
                {"title": "Luck-Key", "year": 2016, "rating": 6.9, "description": "Assassin gets amnesia"},
                {"title": "The Divine Fury", "year": 2019, "rating": 6.3, "description": "Fighter battles demons"},
                {"title": "Peninsula", "year": 2020, "rating": 5.5, "description": "Return to zombie Korea"},
                {"title": "Psychokinesis", "year": 2018, "rating": 5.9, "description": "Man gains telekinesis"}
            ]
        },
"Dramas": {
    "Romantic": [
        {"title": "Crash Landing on You", "year": 2019, "rating": 8.7, "description": "Heiress lands in North Korea"},
        {"title": "Goblin", "year": 2016, "rating": 8.6, "description": "Immortal goblin seeks bride"},
        {"title": "Descendants of the Sun", "year": 2016, "rating": 8.2, "description": "Soldier and doctor romance"},
        {"title": "Hotel Del Luna", "year": 2019, "rating": 8.1, "description": "Hotel for ghosts"},
        {"title": "It's Okay to Not Be Okay", "year": 2020, "rating": 8.7, "description": "Caretaker and children's author"},
        {"title": "Hometown Cha-Cha-Cha", "year": 2021, "rating": 8.1, "description": "Dentist moves to village"},
        {"title": "What's Wrong with Secretary Kim", "year": 2018, "rating": 8.0, "description": "Secretary quits job"},
        {"title": "Strong Woman Do Bong-soon", "year": 2017, "rating": 8.2, "description": "Woman with super strength"},
        {"title": "Her Private Life", "year": 2019, "rating": 7.6, "description": "Curator hides fangirl life"},
        {"title": "Business Proposal", "year": 2022, "rating": 8.1, "description": "Employee goes on blind date as friend"}
    ],
    "Action": [
        {"title": "Vincenzo", "year": 2021, "rating": 8.4, "description": "Italian mafia lawyer in Korea"},
        {"title": "Taxi Driver", "year": 2021, "rating": 8.2, "description": "Taxi service for revenge"},
        {"title": "Bad and Crazy", "year": 2021, "rating": 7.8, "description": "Corrupt cop meets alter ego"},
        {"title": "The K2", "year": 2016, "rating": 7.4, "description": "Former soldier becomes bodyguard"},
        {"title": "City Hunter", "year": 2011, "rating": 7.9, "description": "Man seeks revenge on corrupt"},
        {"title": "Healer", "year": 2014, "rating": 8.1, "description": "Night courier gets involved"},
        {"title": "Vagabond", "year": 2019, "rating": 7.6, "description": "Stuntman uncovers conspiracy"},
        {"title": "Iris", "year": 2009, "rating": 7.7, "description": "South Korean NSS agents"},
        {"title": "The Fiery Priest", "year": 2019, "rating": 8.0, "description": "Hot-tempered priest fights crime"},
        {"title": "My Name", "year": 2021, "rating": 7.8, "description": "Woman infiltrates police"}
    ],
    "Comedy": [
        {"title": "Weightlifting Fairy Kim Bok-joo", "year": 2016, "rating": 8.2, "description": "Female weightlifter's life"},
        {"title": "Welcome to Waikiki", "year": 2018, "rating": 8.2, "description": "Friends run guesthouse"},
        {"title": "The Sound of Your Heart", "year": 2016, "rating": 8.3, "description": "Cartoonist's daily life"},
        {"title": "Reply 1988", "year": 2015, "rating": 9.1, "description": "Families in 1988 neighborhood"},
        {"title": "Hospital Playlist", "year": 2020, "rating": 8.8, "description": "Five doctors and friends"},
        {"title": "Prison Playbook", "year": 2017, "rating": 8.4, "description": "Baseball player in prison"},
        {"title": "Chief Kim", "year": 2017, "rating": 8.3, "description": "Accountant fights corruption"},
        {"title": "Pegasus Market", "year": 2019, "rating": 8.0, "description": "Eccentric supermarket manager"},
        {"title": "Eulachacha Waikiki", "year": 2018, "rating": 8.2, "description": "Three friends' guesthouse chaos"},
        {"title": "Live", "year": 2018, "rating": 8.1, "description": "Rookie police officers"}
    ],
    "Thriller": [
        {"title": "Squid Game", "year": 2021, "rating": 8.0, "description": "Deadly survival games"},
        {"title": "Kingdom", "year": 2019, "rating": 8.3, "description": "Zombies in Joseon dynasty"},
        {"title": "Sweet Home", "year": 2020, "rating": 7.3, "description": "Residents fight monsters"},
        {"title": "Strangers from Hell", "year": 2019, "rating": 7.8, "description": "Man in sinister boarding house"},
        {"title": "Signal", "year": 2016, "rating": 8.5, "description": "Time-connecting walkie-talkie"},
        {"title": "Tunnel", "year": 2017, "rating": 8.0, "description": "Detective travels through time"},
        {"title": "Beyond Evil", "year": 2021, "rating": 8.4, "description": "Detectives solve serial murders"},
        {"title": "Mouse", "year": 2021, "rating": 8.7, "description": "Can psychopaths be identified?"},
        {"title": "Flower of Evil", "year": 2020, "rating": 8.0, "description": "Man hides dark past"},
        {"title": "My Name", "year": 2021, "rating": 7.8, "description": "Woman infiltrates police"}
    ],
    "Horror": [
        {"title": "Sweet Home", "year": 2020, "rating": 7.3, "description": "Residents fight monsters"},
        {"title": "Kingdom", "year": 2019, "rating": 8.3, "description": "Zombie plague in Joseon"},
        {"title": "The Guest", "year": 2018, "rating": 7.8, "description": "Exorcist, priest, detective vs demon"},
        {"title": "Possessed", "year": 2019, "rating": 7.3, "description": "Detective and psychic hunt spirits"},
        {"title": "Ghost Doctor", "year": 2022, "rating": 7.5, "description": "Ghost doctor possesses resident"},
        {"title": "Hellbound", "year": 2021, "rating": 6.4, "description": "Supernatural beings condemn people"},
        {"title": "Gyeongseong Creature", "year": 2023, "rating": 6.9, "description": "Monsters in 1945 Korea"},
        {"title": "The Uncanny Counter", "year": 2020, "rating": 7.9, "description": "Demon hunters in human form"},
        {"title": "Dark Hole", "year": 2021, "rating": 5.5, "description": "Black smoke turns people into monsters"},
        {"title": "Lovely Horribly", "year": 2018, "rating": 6.8, "description": "Couple shares fate, sees ghosts"}
    ],
    "Sci-Fi": [
        {"title": "Memories of the Alhambra", "year": 2018, "rating": 7.6, "description": "AR game becomes reality"},
        {"title": "Circle", "year": 2017, "rating": 7.7, "description": "Alien invasion and utopian city"},
        {"title": "Sisyphus: The Myth", "year": 2021, "rating": 7.0, "description": "Engineer and time traveler"},
        {"title": "Alice", "year": 2020, "rating": 6.9, "description": "Time travel and parallel worlds"},
        {"title": "SF8", "year": 2020, "rating": 6.2, "description": "Sci-fi anthology series"},
        {"title": "Abyss", "year": 2019, "rating": 7.0, "description": "Resurrection through mysterious orb"},
        {"title": "Are You Human?", "year": 2018, "rating": 7.5, "description": "Robot replaces human"},
        {"title": "My Holo Love", "year": 2020, "rating": 7.0, "description": "Woman falls for AI hologram"},
        {"title": "The King: Eternal Monarch", "year": 2020, "rating": 8.0, "description": "King travels parallel worlds"},
        {"title": "Doctor John", "year": 2019, "rating": 7.8, "description": "Anesthesiologist with special ability"}
    ],
    "Motivational": [
        {"title": "Move to Heaven", "year": 2021, "rating": 8.8, "description": "Trauma cleaners tell stories"},
        {"title": "Navillera", "year": 2021, "rating": 8.8, "description": "70-year-old learns ballet"},
        {"title": "Twenty-Five Twenty-One", "year": 2022, "rating": 8.6, "description": "Fencers in 1998 financial crisis"},
        {"title": "Racket Boys", "year": 2021, "rating": 8.0, "description": "Middle school badminton team"},
        {"title": "Hot Stove League", "year": 2019, "rating": 8.6, "description": "Baseball team rebuild"},
        {"title": "Do You Like Brahms?", "year": 2020, "rating": 7.3, "description": "Classical musicians' struggles"},
        {"title": "Start-Up", "year": 2020, "rating": 8.0, "description": "Young entrepreneurs in tech"},
        {"title": "Itaewon Class", "year": 2020, "rating": 8.2, "description": "Ex-convict opens restaurant"},
        {"title": "Dream High", "year": 2011, "rating": 7.6, "description": "Students at performing arts school"},
        {"title": "Fight for My Way", "year": 2017, "rating": 8.0, "description": "Four friends chase dreams"}
    ],
    "Fantasy": [
        {"title": "Alchemy of Souls", "year": 2022, "rating": 8.7, "description": "Soul-shifting mages"},
        {"title": "Tale of the Nine Tailed", "year": 2020, "rating": 7.5, "description": "Nine-tailed fox in modern world"},
        {"title": "My Roommate is a Gumiho", "year": 2021, "rating": 7.4, "description": "Girl swallows gumiho's bead"},
        {"title": "The Uncanny Counter", "year": 2020, "rating": 7.9, "description": "Demon hunters with powers"},
        {"title": "Doom at Your Service", "year": 2021, "rating": 7.5, "description": "Woman summons messenger of doom"},
        {"title": "Angel's Last Mission: Love", "year": 2019, "rating": 7.7, "description": "Angel helps blind ballerina"},
        {"title": "The Legend of the Blue Sea", "year": 2016, "rating": 8.1, "description": "Mermaid and con artist"},
        {"title": "Moon Lovers: Scarlet Heart Ryeo", "year": 2016, "rating": 8.2, "description": "Time travel to Goryeo dynasty"},
        {"title": "My Love from the Star", "year": 2013, "rating": 8.2, "description": "Alien and actress romance"},
        {"title": "W: Two Worlds", "year": 2016, "rating": 8.0, "description": "Woman enters webtoon world"}
             ]
        }
    },
    "Japanese": {
        "Movies": {
            "Romantic": [
                {"title": "Your Name", "year": 2016, "rating": 8.4, "description": "Two teenagers swap bodies"},
                {"title": "Weathering with You", "year": 2019, "rating": 7.5, "description": "Boy meets girl who controls weather"},
                {"title": "5 Centimeters per Second", "year": 2007, "rating": 7.5, "description": "Three tales of distant love"},
                {"title": "A Silent Voice", "year": 2016, "rating": 8.1, "description": "Bully seeks redemption"},
                {"title": "The Garden of Words", "year": 2013, "rating": 7.4, "description": "Student and teacher meet in park"},
                {"title": "I Want to Eat Your Pancreas", "year": 2018, "rating": 7.9, "description": "Boy befriends dying girl"},
                {"title": "Love Letter", "year": 1995, "rating": 7.9, "description": "Woman writes to deceased fiancé"},
                {"title": "Josee, the Tiger and the Fish", "year": 2003, "rating": 7.6, "description": "Student cares for disabled girl"},
                {"title": "Orange", "year": 2015, "rating": 6.3, "description": "Girl receives letter from future"},
                {"title": "My Tomorrow, Your Yesterday", "year": 2016, "rating": 7.4, "description": "Couple experiences time differently"}
            ],
            "Action": [
                {"title": "Rurouni Kenshin", "year": 2012, "rating": 7.4, "description": "Former assassin becomes wanderer"},
                {"title": "13 Assassins", "year": 2010, "rating": 7.5, "description": "Samurai fight evil lord"},
                {"title": "Azumi", "year": 2003, "rating": 6.8, "description": "Female assassin on mission"},
                {"title": "The Raid", "year": 2011, "rating": 7.6, "description": "SWAT team in building"},
                {"title": "Battle Royale", "year": 2000, "rating": 7.6, "description": "Students forced to fight"},
                {"title": "Ichi the Killer", "year": 2001, "rating": 7.0, "description": "Yakuza enforcer hunts killer"},
                {"title": "Versus", "year": 2000, "rating": 6.4, "description": "Zombies and yakuza"},
                {"title": "Sword of the Stranger", "year": 2007, "rating": 7.8, "description": "Ronin protects boy"},
                {"title": "High & Low", "year": 2016, "rating": 6.6, "description": "Gang war in city"},
                {"title": "Bleach", "year": 2018, "rating": 6.3, "description": "Teen becomes soul reaper"}
            ],
            "Comedy": [
                {"title": "Tampopo", "year": 1985, "rating": 7.9, "description": "Quest for perfect ramen"},
                {"title": "Kamikaze Girls", "year": 2004, "rating": 7.2, "description": "Unlikely friendship between girls"},
                {"title": "Wood Job!", "year": 2014, "rating": 7.5, "description": "City boy becomes lumberjack"},
                {"title": "The Full-Time Wife Escapist", "year": 2016, "rating": 7.6, "description": "Fake marriage arrangement"},
                {"title": "Swing Girls", "year": 2004, "rating": 7.5, "description": "Girls form jazz band"},
                {"title": "Survival Family", "year": 2016, "rating": 7.2, "description": "Family survives power outage"},
                {"title": "Waterboys", "year": 2001, "rating": 6.8, "description": "Boys synchronized swimming team"},
                {"title": "Funny Bunny", "year": 2015, "rating": 6.4, "description": "Comedy about love and music"},
                {"title": "Nodame Cantabile", "year": 2006, "rating": 7.1, "description": "Music students romance"},
                {"title": "The Uchoten Hotel", "year": 2006, "rating": 6.8, "description": "Hotel staff on New Year's Eve"}
            ],
            "Thriller": [
                {"title": "Confessions", "year": 2010, "rating": 7.7, "description": "Teacher seeks revenge on students"},
                {"title": "The Third Murder", "year": 2017, "rating": 6.7, "description": "Lawyer defends mysterious client"},
                {"title": "Creepy", "year": 2016, "rating": 6.3, "description": "Criminologist investigates neighbor"},
                {"title": "Cure", "year": 1997, "rating": 7.5, "description": "Detective hunts hypnotic killer"},
                {"title": "Lesson of the Evil", "year": 2012, "rating": 6.6, "description": "Psychopath teacher kills students"},
                {"title": "The World of Kanako", "year": 2014, "rating": 6.5, "description": "Father searches for daughter"},
                {"title": "Helter Skelter", "year": 2012, "rating": 6.5, "description": "Model's dark obsession"},
                {"title": "Killers", "year": 2014, "rating": 6.4, "description": "Serial killers connected online"},
                {"title": "Before We Vanish", "year": 2017, "rating": 6.1, "description": "Aliens take human concepts"},
                {"title": "The Chasing World", "year": 2008, "rating": 6.1, "description": "Game of deadly tag"}
            ],
            "Horror": [
                {"title": "Ringu", "year": 1998, "rating": 7.2, "description": "Cursed videotape kills viewers"},
                {"title": "Ju-on: The Grudge", "year": 2002, "rating": 6.7, "description": "Cursed house haunts visitors"},
                {"title": "Dark Water", "year": 2002, "rating": 6.7, "description": "Mother and daughter haunted"},
                {"title": "Pulse", "year": 2001, "rating": 6.5, "description": "Ghosts invade through internet"},
                {"title": "Audition", "year": 1999, "rating": 7.2, "description": "Widower's date has dark secret"},
                {"title": "One Missed Call", "year": 2003, "rating": 6.2, "description": "Phone calls predict deaths"},
                {"title": "Noroi: The Curse", "year": 2005, "rating": 7.0, "description": "Documentary crew investigates paranormal"},
                {"title": "Kairo", "year": 2001, "rating": 6.5, "description": "Internet ghosts spread"},
                {"title": "Corpse Party", "year": 2015, "rating": 4.8, "description": "Students trapped in haunted school"},
                {"title": "The Complex", "year": 2013, "rating": 6.1, "description": "Girl sees boy's ghost"}
            ],
            "Sci-Fi": [
                {"title": "Ghost in the Shell", "year": 1995, "rating": 8.0, "description": "Cyborg cop hunts hacker"},
                {"title": "Akira", "year": 1988, "rating": 8.0, "description": "Biker gains psychic powers"},
                {"title": "Paprika", "year": 2006, "rating": 7.7, "description": "Device allows dream invasion"},
                {"title": "Memories", "year": 1995, "rating": 7.5, "description": "Sci-fi anthology"},
                {"title": "Appleseed", "year": 2004, "rating": 7.0, "description": "Soldier in utopian city"},
                {"title": "Metropolis", "year": 2001, "rating": 7.2, "description": "Detective in futuristic city"},
                {"title": "Gantz", "year": 2011, "rating": 6.3, "description": "Dead people fight aliens"},
                {"title": "Vexille", "year": 2007, "rating": 6.8, "description": "Agent infiltrates Japan"},
                {"title": "Inuyashiki", "year": 2018, "rating": 6.6, "description": "Old man becomes cyborg"},
                {"title": "Time of Eve", "year": 2010, "rating": 7.4, "description": "Cafe where humans and androids mix"}
            ],
            "Motivational": [
                {"title": "Departures", "year": 2008, "rating": 8.0, "description": "Cellist becomes mortician"},
                {"title": "Hachi: A Dog's Tale", "year": 2009, "rating": 8.1, "description": "Loyal dog waits for owner"},
                {"title": "Stand by Me Doraemon", "year": 2014, "rating": 7.3, "description": "Robot cat helps boy"},
                {"title": "Flying Colors", "year": 2015, "rating": 7.3, "description": "Girl studies to enter top university"},
                {"title": "Her Granddaughter", "year": 2015, "rating": 7.1, "description": "Grandmother's love for granddaughter"},
                {"title": "8-Year Engagement", "year": 2017, "rating": 7.2, "description": "Man waits for comatose fiancée"},
                {"title": "Miracle Apples", "year": 2013, "rating": 7.2, "description": "Farmer grows organic apples"},
                {"title": "The Boy and the Beast", "year": 2015, "rating": 7.6, "description": "Boy trained by beast"},
                {"title": "The Peak", "year": 2011, "rating": 6.5, "description": "Ski jumper overcomes obstacles"},
                {"title": "100 Yen Love", "year": 2014, "rating": 7.1, "description": "Woman becomes boxer"}
            ],
            "Fantasy": [
                {"title": "Spirited Away", "year": 2001, "rating": 8.6, "description": "Girl trapped in spirit world"},
                {"title": "Princess Mononoke", "year": 1997, "rating": 8.3, "description": "Prince mediates human-nature conflict"},
                {"title": "Howl's Moving Castle", "year": 2004, "rating": 8.2, "description": "Girl cursed to be old"},
                {"title": "My Neighbor Totoro", "year": 1988, "rating": 8.1, "description": "Sisters meet forest spirits"},
                {"title": "Ponyo", "year": 2008, "rating": 7.6, "description": "Goldfish wants to be human"},
                {"title": "Castle in the Sky", "year": 1986, "rating": 8.0, "description": "Search for floating city"},
                {"title": "Kiki's Delivery Service", "year": 1989, "rating": 7.8, "description": "Young witch starts business"},
                {"title": "The Cat Returns", "year": 2002, "rating": 7.1, "description": "Girl saves cat prince"},
                {"title": "Nausicaä", "year": 1984, "rating": 8.0, "description": "Princess in post-apocalyptic world"},
                {"title": "Arrietty", "year": 2010, "rating": 7.6, "description": "Tiny people live under house"}
            ]
        },
"Dramas": {
    "Romantic": [
        {"title": "Hana Yori Dango", "year": 2005, "rating": 7.9, "description": "Poor girl at elite school"},
        {"title": "Mischievous Kiss", "year": 2013, "rating": 7.7, "description": "Girl pursues smart boy"},
        {"title": "Nodame Cantabile", "year": 2006, "rating": 8.2, "description": "Music students' romance"},
        {"title": "Good Morning Call", "year": 2016, "rating": 7.3, "description": "High schoolers forced to live together"},
        {"title": "Love Shuffle", "year": 2009, "rating": 7.8, "description": "Four couples swap partners"},
        {"title": "Romance is a Bonus Book", "year": 2019, "rating": 7.5, "description": "Editor and writer romance"},
        {"title": "Kimi wa Petto", "year": 2003, "rating": 7.6, "description": "Woman keeps man as pet"},
        {"title": "Last Cinderella", "year": 2013, "rating": 7.3, "description": "Woman finds love at 39"},
        {"title": "Rich Man, Poor Woman", "year": 2012, "rating": 7.7, "description": "IT president and graduate"},
        {"title": "My Boss My Hero", "year": 2006, "rating": 7.8, "description": "Yakuza boss goes to high school"}
    ],
    "Action": [
        {"title": "Gokusen", "year": 2002, "rating": 7.9, "description": "Yakuza heiress teaches delinquents"},
        {"title": "Bloody Monday", "year": 2008, "rating": 7.6, "description": "Hacker fights terrorists"},
        {"title": "Spec", "year": 2010, "rating": 7.5, "description": "Police with supernatural powers"},
        {"title": "Border", "year": 2014, "rating": 7.6, "description": "Detective sees murder victims"},
        {"title": "S: The Last Policeman", "year": 2014, "rating": 7.3, "description": "Elite police unit"},
        {"title": "Crisis", "year": 2017, "rating": 7.4, "description": "Special security squad"},
        {"title": "Unfair", "year": 2006, "rating": 7.5, "description": "Detective investigates murders"},
        {"title": "Ouroboros", "year": 2015, "rating": 7.6, "description": "Detective and yakuza seek revenge"},
        {"title": "Joker", "year": 2010, "rating": 7.8, "description": "Special investigation team"},
        {"title": "Aibou", "year": 2002, "rating": 7.7, "description": "Detective partnerships"}
    ],
    "Comedy": [
        {"title": "My Boss My Hero", "year": 2006, "rating": 7.8, "description": "Yakuza boss in high school"},
        {"title": "Hanzawa Naoki", "year": 2013, "rating": 8.6, "description": "Banker seeks justice"},
        {"title": "Legal High", "year": 2012, "rating": 8.4, "description": "Undefeated lawyer comedy"},
        {"title": "Tiger & Dragon", "year": 2005, "rating": 8.0, "description": "Yakuza becomes rakugo apprentice"},
        {"title": "Gokusen", "year": 2002, "rating": 7.9, "description": "Yakuza teacher handles delinquents"},
        {"title": "Kagi no Kakatta Heya", "year": 2012, "rating": 7.9, "description": "Locked room mysteries"},
        {"title": "Salaryman Kintaro", "year": 1999, "rating": 7.2, "description": "Ex-biker becomes salaryman"},
        {"title": "Lunch Queen", "year": 2002, "rating": 7.6, "description": "Woman works at restaurant"},
        {"title": "Heaven's Coins", "year": 1995, "rating": 7.4, "description": "Heir poses as commoner"},
        {"title": "Trick", "year": 2000, "rating": 8.1, "description": "Magician and physicist duo"}
    ],
    "Thriller": [
        {"title": "Alice in Borderland", "year": 2020, "rating": 7.8, "description": "Friends in deadly game world"},
        {"title": "Death Note", "year": 2015, "rating": 6.3, "description": "Student with killer notebook"},
        {"title": "Erased", "year": 2017, "rating": 7.4, "description": "Man travels back to prevent murders"},
        {"title": "Tokyo Vice", "year": 2022, "rating": 8.0, "description": "American journalist in Tokyo"},
        {"title": "Monster", "year": 2004, "rating": 8.7, "description": "Doctor hunts serial killer"},
        {"title": "The Promised Neverland", "year": 2020, "rating": 5.4, "description": "Orphans escape sinister farm"},
        {"title": "Liar Game", "year": 2007, "rating": 7.8, "description": "Girl in psychological game"},
        {"title": "Bloody Monday", "year": 2008, "rating": 7.6, "description": "Hacker fights terrorists"},
        {"title": "Psycho-Pass", "year": 2012, "rating": 8.3, "description": "Futuristic crime prediction"},
        {"title": "Parasyte", "year": 2014, "rating": 7.4, "description": "Boy with alien parasite"}
    ],
    "Horror": [
        {"title": "Ju-On: Origins", "year": 2020, "rating": 6.3, "description": "Origins of cursed house"},
        {"title": "Dark Water", "year": 2002, "rating": 6.7, "description": "Haunted apartment"},
        {"title": "Kaidan", "year": 2007, "rating": 6.8, "description": "Horror anthology series"},
        {"title": "The Booth", "year": 2005, "rating": 6.4, "description": "Radio DJ experiences horror"},
        {"title": "Tales of Terror", "year": 2004, "rating": 6.5, "description": "Horror story collection"},
        {"title": "Ghost Stories", "year": 2000, "rating": 7.8, "description": "Kids fight paranormal"},
        {"title": "Yami Shibai", "year": 2013, "rating": 6.9, "description": "Paper theater horror"},
        {"title": "Another", "year": 2012, "rating": 7.5, "description": "Cursed classroom deaths"},
        {"title": "Hell Girl", "year": 2006, "rating": 7.0, "description": "Girl sends people to hell"},
        {"title": "Corpse Party", "year": 2015, "rating": 5.8, "description": "Students in haunted school"}
    ],
    "Sci-Fi": [
        {"title": "Gantz", "year": 2004, "rating": 7.2, "description": "Dead people fight aliens"},
        {"title": "Steins;Gate", "year": 2011, "rating": 8.8, "description": "Time travel experiments"},
        {"title": "Psycho-Pass", "year": 2012, "rating": 8.3, "description": "Crime coefficient system"},
        {"title": "Serial Experiments Lain", "year": 1998, "rating": 8.0, "description": "Girl and virtual world"},
        {"title": "Ghost in the Shell: SAC", "year": 2002, "rating": 8.5, "description": "Cyborg police unit"},
        {"title": "Code Geass", "year": 2006, "rating": 8.7, "description": "Prince gains mind control"},
        {"title": "Ergo Proxy", "year": 2006, "rating": 7.9, "description": "Post-apocalyptic mystery"},
        {"title": "Cowboy Bebop", "year": 1998, "rating": 8.9, "description": "Bounty hunters in space"},
        {"title": "Neon Genesis Evangelion", "year": 1995, "rating": 8.5, "description": "Teens pilot giant robots"},
        {"title": "Darker than Black", "year": 2007, "rating": 8.0, "description": "Contractors with powers"}
    ],
    "Motivational": [
        {"title": "Dragon Zakura", "year": 2005, "rating": 7.9, "description": "Teacher helps delinquents enter Tokyo University"},
        {"title": "Great Teacher Onizuka", "year": 1998, "rating": 8.5, "description": "Ex-biker becomes teacher"},
        {"title": "Rookie!", "year": 2001, "rating": 7.8, "description": "Teacher reforms problem class"},
        {"title": "Waterboys", "year": 2003, "rating": 7.6, "description": "Boys synchronized swimming team"},
        {"title": "Nobuta wo Produce", "year": 2005, "rating": 8.0, "description": "Boys help unpopular girl"},
        {"title": "14-year-old Mother", "year": 2006, "rating": 7.3, "description": "Teen pregnancy drama"},
        {"title": "1 Litre of Tears", "year": 2005, "rating": 8.4, "description": "Girl battles incurable disease"},
        {"title": "Omotesando Koukou Chorus Bu!", "year": 2015, "rating": 7.5, "description": "Boys' chorus club"},
        {"title": "Unubore Deka", "year": 2010, "rating": 7.4, "description": "Narcissistic detective"},
        {"title": "Rocket Boys", "year": 2018, "rating": 7.3, "description": "Students build rocket"}
    ],
    "Fantasy": [
        {"title": "My Girlfriend is a Gumiho", "year": 2010, "rating": 7.8, "description": "Nine-tailed fox romance"},
        {"title": "Ouran High School Host Club", "year": 2011, "rating": 7.2, "description": "Girl joins host club"},
        {"title": "The Wallflower", "year": 2010, "rating": 6.8, "description": "Boys transform gloomy girl"},
        {"title": "Midnight Diner", "year": 2009, "rating": 8.5, "description": "Late-night diner stories"},
        {"title": "Nobunaga Concerto", "year": 2014, "rating": 7.6, "description": "Student becomes Nobunaga"},
        {"title": "JIN", "year": 2009, "rating": 8.4, "description": "Surgeon travels to Edo period"},
        {"title": "Maou", "year": 2008, "rating": 7.8, "description": "Lawyer with supernatural power"},
        {"title": "Himitsu no Hanazono", "year": 2007, "rating": 7.4, "description": "Girl discovers manga secret"},
        {"title": "Tatta Hitotsu no Koi", "year": 2006, "rating": 7.3, "description": "Rich and poor romance"},
        {"title": "Attention Please", "year": 2006, "rating": 7.2, "description": "Yankee becomes flight attendant"}
             ]
        }
    },
    "Chinese": {
        "Movies": {
            "Romantic": [
                {"title": "Us and Them", "year": 2018, "rating": 7.4, "description": "Couple's decade-long relationship"},
                {"title": "The Longest Day in Chang'an", "year": 2019, "rating": 7.9, "description": "Romance in Tang Dynasty"},
                {"title": "Love Me If You Dare", "year": 2015, "rating": 7.3, "description": "Psychologist and detective"},
                {"title": "Fleet of Time", "year": 2014, "rating": 5.9, "description": "High school romance"},
                {"title": "Eternal Love", "year": 2017, "rating": 8.2, "description": "Romance across lifetimes"},
                {"title": "Love O2O", "year": 2016, "rating": 6.8, "description": "Gaming romance"},
                {"title": "Somewhere Only We Know", "year": 2015, "rating": 5.8, "description": "Time travel romance"},
                {"title": "The Left Ear", "year": 2015, "rating": 5.4, "description": "Youth love triangle"},
                {"title": "You Are the Apple of My Eye", "year": 2011, "rating": 7.5, "description": "First love in school"},
                {"title": "Secret", "year": 2007, "rating": 7.5, "description": "Music student travels through time"}
            ],
            "Action": [
                {"title": "Wolf Warrior 2", "year": 2017, "rating": 5.9, "description": "Soldier fights mercenaries in Africa"},
                {"title": "The Wandering Earth", "year": 2019, "rating": 5.9, "description": "Moving Earth to new star"},
                {"title": "Red Cliff", "year": 2008, "rating": 7.3, "description": "Epic battle in ancient China"},
                {"title": "Ip Man", "year": 2008, "rating": 8.0, "description": "Wing Chun master fights Japanese"},
                {"title": "Hero", "year": 2002, "rating": 7.9, "description": "Assassins target king"},
                {"title": "Crouching Tiger, Hidden Dragon", "year": 2000, "rating": 7.9, "description": "Warriors pursue sword thief"},
                {"title": "The Grandmaster", "year": 2013, "rating": 6.6, "description": "Ip Man's life story"},
                {"title": "Shadow", "year": 2018, "rating": 7.0, "description": "Commander's body double"},
                {"title": "Operation Red Sea", "year": 2018, "rating": 6.6, "description": "Navy rescues hostages"},
                {"title": "Detective Chinatown", "year": 2015, "rating": 6.6, "description": "Detectives solve murder in Thailand"}
            ],
            "Comedy": [
                {"title": "Lost in Thailand", "year": 2012, "rating": 6.4, "description": "Business trip comedy"},
                {"title": "Hello Mr. Billionaire", "year": 2018, "rating": 6.1, "description": "Man must spend fortune"},
                {"title": "Goodbye Mr. Loser", "year": 2015, "rating": 7.2, "description": "Man travels back to high school"},
                {"title": "Never Say Die", "year": 2017, "rating": 6.9, "description": "Boxer and reporter swap bodies"},
                {"title": "The Mermaid", "year": 2016, "rating": 6.2, "description": "Mermaid sent to assassinate"},
                {"title": "Lost in Hong Kong", "year": 2015, "rating": 5.6, "description": "Man searches for first love"},
                {"title": "Breakup Buddies", "year": 2014, "rating": 6.3, "description": "Two men on post-breakup road trip"},
                {"title": "Personal Tailor", "year": 2013, "rating": 4.8, "description": "Company fulfills dreams"},
                {"title": "I Love You!", "year": 2002, "rating": 6.5, "description": "Romantic comedy anthology"},
                {"title": "Crazy Stone", "year": 2006, "rating": 7.6, "description": "Thieves compete for jade"}
            ],
            "Thriller": [
                {"title": "Drug War", "year": 2012, "rating": 7.0, "description": "Police infiltrate drug cartel"},
                {"title": "The Invisible Guest", "year": 2016, "rating": 8.1, "description": "Businessman accused of murder"},
                {"title": "Memories of Murder", "year": 2003, "rating": 8.1, "description": "Hunt for serial killer"},
                {"title": "Blind Shaft", "year": 2003, "rating": 7.5, "description": "Miners murder for insurance"},
                {"title": "The Equation of Love and Death", "year": 2008, "rating": 6.3, "description": "Genius mathematician mystery"},
                {"title": "Kekexili: Mountain Patrol", "year": 2004, "rating": 7.6, "description": "Rangers protect Tibetan antelopes"},
                {"title": "The Message", "year": 2009, "rating": 7.1, "description": "Hunt for spy in mansion"},
                {"title": "Caught in the Web", "year": 2012, "rating": 6.7, "description": "Woman's life ruined by viral video"},
                {"title": "Trapped", "year": 2016, "rating": 5.8, "description": "Man kidnapped by brothers"},
                {"title": "The Guilty Ones", "year": 2016, "rating": 6.2, "description": "Police investigate trafficking"}
            ],
            "Horror": [
                {"title": "The Eye", "year": 2002, "rating": 6.6, "description": "Blind woman receives cornea transplant"},
                {"title": "A Chinese Ghost Story", "year": 1987, "rating": 7.4, "description": "Scholar falls for ghost"},
                {"title": "The Maid", "year": 2005, "rating": 5.8, "description": "Maid sees ghosts"},
                {"title": "Rigor Mortis", "year": 2013, "rating": 6.2, "description": "Actor in haunted building"},
                {"title": "The Weird Case", "year": 2019, "rating": 5.4, "description": "Supernatural mystery"},
                {"title": "The Ghost Bride", "year": 2020, "rating": 6.4, "description": "Woman married to ghost"},
                {"title": "Double Vision", "year": 2002, "rating": 6.4, "description": "Detective investigates supernatural murders"},
                {"title": "Painted Skin", "year": 2008, "rating": 6.3, "description": "Demon seduces general"},
                {"title": "The Twins Effect", "year": 2003, "rating": 5.4, "description": "Vampire hunters"},
                {"title": "Corpse Mania", "year": 1981, "rating": 5.7, "description": "Necrophiliac serial killer"}
            ],
            "Sci-Fi": [
                {"title": "The Wandering Earth", "year": 2019, "rating": 5.9, "description": "Humanity moves Earth"},
                {"title": "The Three-Body Problem", "year": 2023, "rating": 6.6, "description": "Aliens invade Earth"},
                {"title": "Warriors of Future", "year": 2022, "rating": 5.6, "description": "Soldiers fight alien plant"},
                {"title": "CJ7", "year": 2008, "rating": 6.4, "description": "Boy befriends alien toy"},
                {"title": "Reset", "year": 2017, "rating": 6.8, "description": "Scientist creates time loop"},
                {"title": "Time Raiders", "year": 2016, "rating": 4.9, "description": "Treasure hunters time travel"},
                {"title": "The Thousand Faces of Dunjia", "year": 2017, "rating": 5.4, "description": "Group fights demons"},
                {"title": "L.O.R.D: Legend of Ravaging Dynasties", "year": 2016, "rating": 5.1, "description": "Princes in fantasy world"},
                {"title": "Battle of Memories", "year": 2017, "rating": 6.9, "description": "Memory removal surgery"},
                {"title": "Animal World", "year": 2018, "rating": 6.4, "description": "Gambler in deadly game"}
            ],
            "Motivational": [
                {"title": "Dying to Survive", "year": 2018, "rating": 7.8, "description": "Man smuggles cheap cancer drugs"},
                {"title": "American Dreams in China", "year": 2013, "rating": 7.0, "description": "Three friends start education company"},
                {"title": "So Young", "year": 2013, "rating": 6.2, "description": "College students pursue dreams"},
                {"title": "Youth", "year": 2017, "rating": 7.1, "description": "Military entertainment troupe"},
                {"title": "Forever Young", "year": 2018, "rating": 5.8, "description": "Teacher inspires students"},
                {"title": "Mr. Six", "year": 2015, "rating": 6.5, "description": "Retired gangster helps son"},
                {"title": "Mountains May Depart", "year": 2015, "rating": 6.9, "description": "Woman's life across decades"},
                {"title": "The Piano in a Factory", "year": 2010, "rating": 7.0, "description": "Laid-off worker pursues music"},
                {"title": "To Live", "year": 1994, "rating": 8.3, "description": "Family survives Chinese history"},
                {"title": "Finding Mr. Right", "year": 2013, "rating": 6.6, "description": "Woman finds love in America"}
            ],
            "Fantasy": [
                {"title": "Journey to the West", "year": 2013, "rating": 6.8, "description": "Demon hunters protect village"},
                {"title": "The Monkey King", "year": 2014, "rating": 5.5, "description": "Monkey King's origin story"},
                {"title": "League of Gods", "year": 2016, "rating": 3.0, "description": "Prince leads rebellion"},
                {"title": "Monster Hunt", "year": 2015, "rating": 6.1, "description": "Man pregnant with monster baby"},
                {"title": "Painted Skin: The Resurrection", "year": 2012, "rating": 6.3, "description": "Fox demon seeks humanity"},
                {"title": "Zhong Kui: Snow Girl", "year": 2015, "rating": 5.3, "description": "Demon hunter and snow demon"},
                {"title": "The White Haired Witch", "year": 2014, "rating": 5.4, "description": "Witch and general's romance"},
                {"title": "The Sorcerer and the White Snake", "year": 2011, "rating": 6.0, "description": "Snake demon and scholar"},
                {"title": "A Chinese Odyssey", "year": 1995, "rating": 7.6, "description": "Monkey King's past life"},
                {"title": "The Mermaid", "year": 2016, "rating": 6.2, "description": "Mermaid and businessman"}
            ]
        },
"Dramas": {
    "Romantic": [
        {"title": "Eternal Love", "year": 2017, "rating": 8.2, "description": "God and goddess across lifetimes"},
        {"title": "Love O2O", "year": 2016, "rating": 7.3, "description": "Online gaming romance"},
        {"title": "Ashes of Love", "year": 2018, "rating": 8.2, "description": "Flower deity without love"},
        {"title": "The Untamed", "year": 2019, "rating": 8.7, "description": "Cultivators fight evil"},
        {"title": "Love Me If You Dare", "year": 2015, "rating": 7.8, "description": "Psychologist and detective"},
        {"title": "Well Intended Love", "year": 2019, "rating": 6.3, "description": "CEO and actress contract marriage"},
        {"title": "Put Your Head on My Shoulder", "year": 2019, "rating": 7.6, "description": "College students fall in love"},
        {"title": "My Sunshine", "year": 2015, "rating": 7.8, "description": "Lawyer and student romance"},
        {"title": "My Amazing Boyfriend", "year": 2016, "rating": 7.2, "description": "Woman and 500-year-old man"},
        {"title": "Accidentally in Love", "year": 2018, "rating": 7.4, "description": "Star and ordinary girl"}
    ],
    "Action": [
        {"title": "Nirvana in Fire", "year": 2015, "rating": 9.2, "description": "Strategic revenge plot"},
        {"title": "The Legend of Fei", "year": 2020, "rating": 7.4, "description": "Martial arts adventure"},
        {"title": "Joy of Life", "year": 2019, "rating": 8.4, "description": "Modern man in ancient world"},
        {"title": "Under the Power", "year": 2019, "rating": 7.6, "description": "Detective and embroiderer"},
        {"title": "Word of Honor", "year": 2021, "rating": 8.6, "description": "Two warriors' journey"},
        {"title": "The Blood of Youth", "year": 2022, "rating": 8.3, "description": "Martial arts heroes"},
        {"title": "Sword Snow Stride", "year": 2021, "rating": 7.9, "description": "Prince's martial arts journey"},
        {"title": "Fighter of the Destiny", "year": 2017, "rating": 7.3, "description": "Boy changes destiny"},
        {"title": "Legend of Fuyao", "year": 2018, "rating": 7.5, "description": "Woman's rise to power"},
        {"title": "The King's Avatar", "year": 2019, "rating": 7.8, "description": "E-sports legend returns"}
    ],
    "Comedy": [
        {"title": "Go Go Squid!", "year": 2019, "rating": 7.5, "description": "Singer and e-sports player"},
        {"title": "My Roommate is a Detective", "year": 2020, "rating": 8.0, "description": "1920s detective trio"},
        {"title": "The Romance of Tiger and Rose", "year": 2020, "rating": 7.8, "description": "Writer enters her script"},
        {"title": "Perfect and Casual", "year": 2020, "rating": 7.3, "description": "Gaming company romance"},
        {"title": "Go Ahead", "year": 2020, "rating": 8.5, "description": "Three families become one"},
        {"title": "Hello, The Sharpshooter", "year": 2022, "rating": 7.2, "description": "Sports shooting romance"},
        {"title": "Lovely Us", "year": 2020, "rating": 8.2, "description": "Five friends in 2000s"},
        {"title": "Crossfire", "year": 2020, "rating": 7.1, "description": "E-sports gaming"},
        {"title": "My Little Happiness", "year": 2021, "rating": 7.5, "description": "Doctor and lawyer romance"},
        {"title": "Falling Into Your Smile", "year": 2021, "rating": 7.4, "description": "Female gamer joins male team"}
    ],
    "Thriller": [
        {"title": "The Bad Kids", "year": 2020, "rating": 8.9, "description": "Three kids witness murder"},
        {"title": "Day and Night", "year": 2017, "rating": 8.5, "description": "Detective with split personality"},
        {"title": "Longest Day in Chang'an", "year": 2019, "rating": 8.5, "description": "24 hours to stop attack"},
        {"title": "Under the Skin", "year": 2022, "rating": 8.3, "description": "Portrait artist solves crimes"},
        {"title": "Sisyphus: The Myth", "year": 2021, "rating": 7.0, "description": "Engineer and time traveler"},
        {"title": "The Lost Tomb", "year": 2015, "rating": 7.5, "description": "Tomb raiders adventures"},
        {"title": "Babel", "year": 2022, "rating": 7.8, "description": "Mystery in apartment building"},
        {"title": "Reset", "year": 2022, "rating": 7.6, "description": "Time loop on bus"},
        {"title": "Justice in the Dark", "year": 2023, "rating": 7.9, "description": "Professor and captain solve crimes"},
        {"title": "Who's the Murderer", "year": 2016, "rating": 7.7, "description": "Detective variety show"}
    ],
    "Horror": [
        {"title": "The Ghost Bride", "year": 2020, "rating": 6.4, "description": "Woman married to ghost"},
        {"title": "Court Lady", "year": 2021, "rating": 7.3, "description": "Tang Dynasty mystery"},
        {"title": "Ancient Detective", "year": 2020, "rating": 7.5, "description": "Detective solves cases"},
        {"title": "Mysterious Lotus Casebook", "year": 2023, "rating": 8.1, "description": "Martial arts mystery"},
        {"title": "Strange Tales of Tang Dynasty", "year": 2022, "rating": 7.9, "description": "Tang Dynasty detective"},
        {"title": "Dark Tales", "year": 2021, "rating": 6.8, "description": "Horror anthology"},
        {"title": "The Sleuth of Ming Dynasty", "year": 2020, "rating": 7.7, "description": "Ming Dynasty mysteries"},
        {"title": "Detective L", "year": 2019, "rating": 6.9, "description": "Republican era detective"},
        {"title": "Tomb of the Sea", "year": 2018, "rating": 7.2, "description": "Underwater tomb exploration"},
        {"title": "Reunion: The Sound of the Providence", "year": 2020, "rating": 7.4, "description": "Tomb raiding trilogy finale"}
    ],
    "Sci-Fi": [
        {"title": "Reset", "year": 2022, "rating": 7.6, "description": "Time loop on bus"},
        {"title": "Parallel World", "year": 2023, "rating": 6.8, "description": "Multiple universes collide"},
        {"title": "My Huckleberry Friends", "year": 2018, "rating": 8.1, "description": "High school friends in 90s"},
        {"title": "Shuttle Love Millennium", "year": 2015, "rating": 6.9, "description": "Time travel romance"},
        {"title": "Love Through a Millennium", "year": 2013, "rating": 7.6, "description": "Ancient general in modern times"},
        {"title": "Back to the Brink", "year": 2024, "rating": 7.2, "description": "Future cop in present"},
        {"title": "The King's Avatar", "year": 2019, "rating": 7.8, "description": "Virtual reality gaming"},
        {"title": "Cross Fire", "year": 2020, "rating": 7.1, "description": "E-sports virtual world"},
        {"title": "Novoland: Eagle Flag", "year": 2019, "rating": 6.8, "description": "Fantasy continent war"},
        {"title": "Ever Night", "year": 2018, "rating": 7.8, "description": "Cultivation fantasy world"}
    ],
    "Motivational": [
        {"title": "A Love So Beautiful", "year": 2017, "rating": 8.1, "description": "High school love story"},
        {"title": "Go Ahead", "year": 2020, "rating": 8.5, "description": "Found family grows together"},
        {"title": "Hikaru no Go", "year": 2020, "rating": 7.8, "description": "Boy learns Go game"},
        {"title": "All About Secrets", "year": 2016, "rating": 7.2, "description": "High school friendship"},
        {"title": "With You", "year": 2020, "rating": 7.6, "description": "Medical students during SARS"},
        {"title": "Sunshine of My Life", "year": 2020, "rating": 7.4, "description": "Fashion designer's journey"},
        {"title": "Skate Into Love", "year": 2020, "rating": 7.7, "description": "Ice hockey romance"},
        {"title": "The Oath of Love", "year": 2022, "rating": 7.6, "description": "Doctor and violinist"},
        {"title": "Find Yourself", "year": 2020, "rating": 7.5, "description": "Older woman younger man"},
        {"title": "Nothing But Thirty", "year": 2020, "rating": 7.8, "description": "Three women at thirty"}
    ],
    "Fantasy": [
        {"title": "The Untamed", "year": 2019, "rating": 8.7, "description": "Cultivation world adventures"},
        {"title": "Ashes of Love", "year": 2018, "rating": 8.2, "description": "Immortal realm romance"},
        {"title": "Eternal Love", "year": 2017, "rating": 8.2, "description": "Three lifetimes of love"},
        {"title": "Love and Redemption", "year": 2020, "rating": 8.0, "description": "Immortals and demons"},
        {"title": "The Blue Whisper", "year": 2022, "rating": 7.6, "description": "Merman and demon hunter"},
        {"title": "Ancient Love Poetry", "year": 2021, "rating": 7.5, "description": "Gods' forbidden love"},
        {"title": "The Legends", "year": 2019, "rating": 7.8, "description": "Demon and god's romance"},
        {"title": "Love Between Fairy and Devil", "year": 2022, "rating": 8.7, "description": "Orchid fairy and Moon Lord"},
        {"title": "Till the End of the Moon", "year": 2023, "rating": 7.9, "description": "Prevent demon god's rise"},
        {"title": "Back From the Brink", "year": 2023, "rating": 7.8, "description": "Dragon and cultivator"}
            ]
        }
    }
}

def get_content(industry, content_type, genre):
    """Retrieve content based on selections"""
    try:
        return entertainment_database[industry][content_type][genre]
    except KeyError:
        return []

# Title
st.title("🎬 Entertainment Finder")
st.markdown("### Discover movies and dramas from around the world")

# Create three columns for filters
col1, col2, col3 = st.columns(3)

with col1:
    industry = st.selectbox(
        "🌍 Select Entertainment Industry",
        ["Bollywood", "Hollywood", "Korean", "Japanese", "Chinese"],
        help="Choose the entertainment industry"
    )

with col2:
    content_type = st.selectbox(
        "📺 Content Type",
        ["Movies", "Dramas"],
        help="Select movies or drama series"
    )

with col3:
    genre = st.selectbox(
        "🎭 Genre",
        ["Romantic", "Action", "Comedy", "Thriller", "Horror", "Sci-Fi", "Motivational", "Fantasy"],
        help="Choose your preferred genre"
    )

# Add search button
if st.button("🔍 Search", type="primary", use_container_width=True):
    st.markdown("---")
    
    # Get content
    content_list = get_content(industry, content_type, genre)
    
    if content_list:
        st.success(f"Found {len(content_list)} {genre} {content_type} from {industry}!")
        st.markdown(f"### 🎯 Results: {genre} {content_type} from {industry}")
        
        # Display content in a nice format
        for idx, item in enumerate(content_list, 1):
            with st.container():
                st.markdown(f"""
                <div class="movie-card">
                    <div class="movie-title">{idx}. {item['title']} ({item['year']})</div>
                    <div class="movie-info">⭐ <span class="rating">IMDb: {item['rating']}/10</span></div>
                    <div class="movie-info">📝 {item['description']}</div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.warning(f"No {genre} {content_type} found for {industry}. Try a different combination!")

# Add footer with info
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>💡 Tip: Select different combinations to discover new entertainment!</p>
        <p>All ratings are from IMDb</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar with additional information
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This app helps you discover movies and dramas from:
    - 🇮🇳 Bollywood
    - 🇺🇸 Hollywood
    - 🇰🇷 Korean Entertainment
    - 🇯🇵 Japanese Entertainment
    - 🇨🇳 Chinese Entertainment
    
    **Features:**
    - Browse by industry
    - Filter by content type
    - Select your favorite genre
    - View IMDb ratings
    
    **Genres Available:**
    - Romantic ❤️
    - Action 💥
    - Comedy 😂
    - Thriller 🔪
    - Horror 👻
    - Sci-Fi 🚀
    - Motivational 💪
    - Fantasy ✨
    """)
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    st.info(f"""
    - **Industries:** 5
    - **Genres:** 8
    - **Total Content:** 400+
    """)