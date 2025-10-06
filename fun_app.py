import streamlit as st
import random
import time
from datetime import datetime

# Page config
st.set_page_config(
    page_title="🎮 Fun Games Hub",
    page_icon="🎮",
    layout="wide"
)

# Initialize session state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'game_history' not in st.session_state:
    st.session_state.game_history = []

# Main title
st.title("🎮 Mazedaar Games Hub")
st.markdown("---")

# Sidebar for game selection
st.sidebar.title("🎯 Games Menu")
game_choice = st.sidebar.selectbox(
    "Koi game choose karein:",
    ["🏠 Home", "🔢 Number Guessing", "🎲 Lucky Dice", "🧠 Memory Test", "🎯 Quick Math", "📊 Your Stats"]
)

# Home Page
if game_choice == "🏠 Home":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 🔢 Number Guessing
        1 se 100 tak ka number guess karein!
        """)
    
    with col2:
        st.markdown("""
        ### 🎲 Lucky Dice
        Dice roll karke apni kismat azmayen!
        """)
    
    with col3:
        st.markdown("""
        ### 🧠 Memory Test
        Numbers yaad rakhne ka challenge!
        """)
    
    st.markdown("### 🏆 Aaj ka Challenge")
    if st.button("🎯 Random Game Khelen!"):
        games = ["🔢 Number Guessing", "🎲 Lucky Dice", "🧠 Memory Test", "🎯 Quick Math"]
        random_game = random.choice(games)
        st.success(f"Aaj ka game: {random_game}")
        st.balloons()

# Number Guessing Game
elif game_choice == "🔢 Number Guessing":
    st.header("🔢 Number Guessing Game")
    
    if 'target_number' not in st.session_state:
        st.session_state.target_number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
    
    if not st.session_state.game_over:
        st.write("Main ne 1 se 100 tak ka ek number socha hai. Guess kariye!")
        
        guess = st.number_input("Apna guess enter karein:", min_value=1, max_value=100, value=50)
        
        if st.button("Guess Submit Karein!"):
            st.session_state.attempts += 1
            
            if guess == st.session_state.target_number:
                st.success(f"🎉 Shabash! Sahi jawab! {st.session_state.attempts} attempts mein!")
                st.session_state.score += max(10 - st.session_state.attempts, 1)
                st.session_state.game_over = True
                st.balloons()
                
                # Add to history
                st.session_state.game_history.append({
                    'game': 'Number Guessing',
                    'score': max(10 - st.session_state.attempts, 1),
                    'time': datetime.now().strftime("%H:%M")
                })
                
            elif guess < st.session_state.target_number:
                st.warning("📈 Thoda aur bara number try kariye!")
            else:
                st.warning("📉 Thoda chota number try kariye!")
            
            st.info(f"Attempts: {st.session_state.attempts}")
    
    if st.session_state.game_over or st.button("Naya Game"):
        if st.button("Phir se khelen!"):
            del st.session_state.target_number
            st.rerun()

# Lucky Dice Game
elif game_choice == "🎲 Lucky Dice":
    st.header("🎲 Lucky Dice Game")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎲 Dice Roll Karein!", key="dice_roll"):
            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)
            total = dice1 + dice2
            
            st.session_state.last_roll = (dice1, dice2, total)
            
            # Scoring system
            if total == 12:
                points = 20
                message = "🏆 JACKPOT! Double Six!"
            elif total == 7:
                points = 10
                message = "🍀 Lucky Seven!"
            elif dice1 == dice2:
                points = 15
                message = f"🎯 Double {dice1}s!"
            else:
                points = total
                message = f"🎲 Total: {total}"
            
            st.session_state.score += points
            st.success(f"{message} (+{points} points)")
            
            # Add to history
            st.session_state.game_history.append({
                'game': 'Lucky Dice',
                'score': points,
                'time': datetime.now().strftime("%H:%M")
            })
    
    with col2:
        if hasattr(st.session_state, 'last_roll'):
            dice1, dice2, total = st.session_state.last_roll
            st.markdown(f"""
            ### Last Roll:
            🎲 Dice 1: **{dice1}**  
            🎲 Dice 2: **{dice2}**  
            🎯 Total: **{total}**
            """)

# Memory Test Game
elif game_choice == "🧠 Memory Test":
    st.header("🧠 Memory Test Challenge")
    
    if 'memory_sequence' not in st.session_state:
        st.session_state.memory_sequence = []
        st.session_state.memory_level = 1
        st.session_state.show_sequence = False
        st.session_state.user_input = ""
    
    st.write(f"Level: {st.session_state.memory_level}")
    
    if st.button("Naya Sequence Generate Karein"):
        sequence_length = 3 + st.session_state.memory_level
        st.session_state.memory_sequence = [random.randint(1, 9) for _ in range(sequence_length)]
        st.session_state.show_sequence = True
        st.session_state.user_input = ""
    
    if st.session_state.show_sequence and st.session_state.memory_sequence:
        st.success("Ye numbers yaad rakhiye:")
        st.markdown(f"### {' - '.join(map(str, st.session_state.memory_sequence))}")
        
        if st.button("Numbers Hide Karein"):
            st.session_state.show_sequence = False
    
    if not st.session_state.show_sequence and st.session_state.memory_sequence:
        user_answer = st.text_input("Numbers enter kariye (space se separate):")
        
        if st.button("Check Answer"):
            try:
                user_numbers = list(map(int, user_answer.split()))
                if user_numbers == st.session_state.memory_sequence:
                    st.success("🎉 Perfect! Next level!")
                    points = st.session_state.memory_level * 5
                    st.session_state.score += points
                    st.session_state.memory_level += 1
                    st.session_state.memory_sequence = []
                    
                    # Add to history
                    st.session_state.game_history.append({
                        'game': 'Memory Test',
                        'score': points,
                        'time': datetime.now().strftime("%H:%M")
                    })
                else:
                    st.error("❌ Galat! Try again.")
                    st.info(f"Sahi answer: {' '.join(map(str, st.session_state.memory_sequence))}")
            except:
                st.error("Numbers properly enter kariye!")

# Quick Math Game
elif game_choice == "🎯 Quick Math":
    st.header("🎯 Quick Math Challenge")
    
    if 'math_problem' not in st.session_state:
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        operation = random.choice(['+', '-', '*'])
        
        if operation == '+':
            answer = a + b
        elif operation == '-':
            answer = a - b
        else:
            answer = a * b
            
        st.session_state.math_problem = (a, b, operation, answer)
        st.session_state.start_time = time.time()
    
    a, b, operation, correct_answer = st.session_state.math_problem
    
    st.markdown(f"### {a} {operation} {b} = ?")
    
    user_answer = st.number_input("Answer:", value=0)
    
    if st.button("Submit Answer"):
        time_taken = time.time() - st.session_state.start_time
        
        if user_answer == correct_answer:
            if time_taken < 5:
                points = 15
                message = "⚡ Lightning Fast!"
            elif time_taken < 10:
                points = 10
                message = "🚀 Great Speed!"
            else:
                points = 5
                message = "✅ Correct!"
            
            st.success(f"{message} (+{points} points)")
            st.session_state.score += points
            
            # Add to history
            st.session_state.game_history.append({
                'game': 'Quick Math',
                'score': points,
                'time': datetime.now().strftime("%H:%M")
            })
        else:
            st.error(f"❌ Galat! Sahi answer: {correct_answer}")
        
        # Reset for new problem
        del st.session_state.math_problem
        if st.button("Next Problem"):
            st.rerun()

# Stats Page
elif game_choice == "📊 Your Stats":
    st.header("📊 Aapke Game Stats")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("🏆 Total Score", st.session_state.score)
        st.metric("🎮 Games Played", len(st.session_state.game_history))
    
    with col2:
        if st.session_state.game_history:
            avg_score = sum(game['score'] for game in st.session_state.game_history) / len(st.session_state.game_history)
            st.metric("📈 Average Score", f"{avg_score:.1f}")
    
    if st.session_state.game_history:
        st.subheader("🕒 Recent Games")
        for game in st.session_state.game_history[-5:]:
            st.write(f"⏰ {game['time']} - {game['game']} - Score: {game['score']}")
    
    if st.button("🔄 Reset All Stats"):
        st.session_state.score = 0
        st.session_state.game_history = []
        st.success("Stats reset ho gaye!")
        st.rerun()

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col2:
    st.markdown(f"### 🏆 Current Score: {st.session_state.score}")