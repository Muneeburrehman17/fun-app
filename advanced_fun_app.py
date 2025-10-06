import streamlit as st
import random
import time
import json
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import io
import base64

# Advanced Page Configuration
st.set_page_config(
    page_title="🚀 Advanced Gaming Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for advanced styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .game-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .score-display {
        background: linear-gradient(45deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        font-size: 1.2em;
        font-weight: bold;
    }
    .stButton > button {
        background: linear-gradient(45deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

# Initialize Advanced Session State
def init_session_state():
    defaults = {
        'user_profile': {'name': 'Player', 'level': 1, 'xp': 0, 'achievements': []},
        'total_score': 0,
        'game_history': [],
        'daily_streak': 0,
        'last_played': None,
        'leaderboard': [],
        'settings': {'difficulty': 'Medium', 'sound': True, 'theme': 'Dark'},
        'achievements_unlocked': [],
        'current_challenge': None
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_session_state()

# Advanced Functions
def calculate_level(xp):
    return int(xp // 100) + 1

def add_xp(points):
    old_level = st.session_state.user_profile['level']
    st.session_state.user_profile['xp'] += points
    new_level = calculate_level(st.session_state.user_profile['xp'])
    st.session_state.user_profile['level'] = new_level
    
    if new_level > old_level:
        st.balloons()
        st.success(f"🎉 Level Up! Welcome to Level {new_level}!")

def check_achievements(game_type, score, time_taken=None):
    achievements = []
    
    # Score-based achievements
    if score >= 50:
        achievements.append("🏆 High Scorer")
    if score >= 100:
        achievements.append("💎 Century Maker")
    
    # Game-specific achievements
    if game_type == "Number Guessing" and score >= 8:
        achievements.append("🎯 Mind Reader")
    elif game_type == "Quick Math" and time_taken and time_taken < 3:
        achievements.append("⚡ Lightning Calculator")
    elif game_type == "Memory Test" and score >= 25:
        achievements.append("🧠 Memory Master")
    
    # Add new achievements
    for achievement in achievements:
        if achievement not in st.session_state.achievements_unlocked:
            st.session_state.achievements_unlocked.append(achievement)
            st.success(f"🏅 Achievement Unlocked: {achievement}")

def create_performance_chart():
    if not st.session_state.game_history:
        return None
    
    df = pd.DataFrame(st.session_state.game_history)
    df['datetime'] = pd.to_datetime(df['time'], format='%H:%M')
    
    fig = px.line(df, x='datetime', y='score', color='game',
                  title='🏆 Performance Over Time',
                  labels={'score': 'Score', 'datetime': 'Time'})
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font_color='white'
    )
    return fig

def generate_daily_challenge():
    challenges = [
        {"type": "Score Challenge", "target": 50, "description": "Score 50+ points in any game"},
        {"type": "Speed Challenge", "target": 5, "description": "Complete Quick Math in under 5 seconds"},
        {"type": "Streak Challenge", "target": 3, "description": "Win 3 games in a row"},
        {"type": "Memory Challenge", "target": 5, "description": "Reach Level 5 in Memory Test"}
    ]
    return random.choice(challenges)

# Header with user info
st.markdown("""
<div class="main-header">
    <h1>🚀 Advanced Gaming Hub - Elite Edition</h1>
    <p>Next-Generation Interactive Gaming Experience</p>
</div>
""", unsafe_allow_html=True)

# Advanced Sidebar
with st.sidebar:
    st.markdown("### 👤 Player Profile")
    
    # User Profile Section
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Level", st.session_state.user_profile['level'])
    with col2:
        st.metric("XP", st.session_state.user_profile['xp'])
    
    # XP Progress Bar
    current_level_xp = st.session_state.user_profile['xp'] % 100
    st.progress(current_level_xp / 100)
    st.caption(f"Progress to Level {st.session_state.user_profile['level'] + 1}")
    
    st.markdown("---")
    
    # Daily Challenge
    st.markdown("### 🎯 Daily Challenge")
    if st.session_state.current_challenge is None:
        st.session_state.current_challenge = generate_daily_challenge()
    
    challenge = st.session_state.current_challenge
    st.info(f"**{challenge['type']}**\n{challenge['description']}")
    
    st.markdown("---")
    
    # Game Selection
    st.markdown("### 🎮 Game Selection")
    game_choice = st.selectbox(
        "Choose your adventure:",
        ["🏠 Dashboard", "🔢 Smart Number Hunt", "🎲 Quantum Dice", "🧠 Neural Memory", 
         "🎯 Rapid Fire Math", "🎨 Color Memory", "🔤 Word Scramble", "📊 Analytics Hub"]
    )

# Main Content Area
if game_choice == "🏠 Dashboard":
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="game-card">
            <h3>🔢 Smart Number Hunt</h3>
            <p>AI-powered number guessing with adaptive difficulty</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="game-card">
            <h3>🎲 Quantum Dice</h3>
            <p>Multi-dimensional dice with bonus multipliers</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="game-card">
            <h3>🧠 Neural Memory</h3>
            <p>Advanced pattern recognition challenges</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick Stats Dashboard
    st.markdown("### 📊 Quick Stats")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🏆 Total Score", st.session_state.total_score)
    with col2:
        st.metric("🎮 Games Played", len(st.session_state.game_history))
    with col3:
        avg_score = np.mean([g['score'] for g in st.session_state.game_history]) if st.session_state.game_history else 0
        st.metric("📈 Avg Score", f"{avg_score:.1f}")
    with col4:
        st.metric("🏅 Achievements", len(st.session_state.achievements_unlocked))
    
    # Performance Chart
    if st.session_state.game_history:
        fig = create_performance_chart()
        if fig:
            st.plotly_chart(fig, use_container_width=True)

elif game_choice == "🔢 Smart Number Hunt":
    st.header("🔢 Smart Number Hunt - AI Edition")
    
    # Difficulty Selection
    difficulty = st.select_slider("Difficulty Level:", 
                                 options=["Beginner", "Intermediate", "Advanced", "Expert", "Legendary"],
                                 value="Intermediate")
    
    # Set range based on difficulty
    ranges = {"Beginner": 50, "Intermediate": 100, "Advanced": 200, "Expert": 500, "Legendary": 1000}
    max_num = ranges[difficulty]
    
    if 'smart_target' not in st.session_state:
        st.session_state.smart_target = random.randint(1, max_num)
        st.session_state.smart_attempts = 0
        st.session_state.smart_hints = []
        st.session_state.smart_game_over = False
    
    if not st.session_state.smart_game_over:
        st.write(f"🎯 I'm thinking of a number between 1 and {max_num}")
        st.write(f"Difficulty: **{difficulty}**")
        
        # Show previous hints
        if st.session_state.smart_hints:
            st.markdown("### 💡 AI Hints:")
            for hint in st.session_state.smart_hints[-3:]:  # Show last 3 hints
                st.info(hint)
        
        col1, col2 = st.columns([3, 1])
        with col1:
            guess = st.number_input("Your guess:", min_value=1, max_value=max_num, value=max_num//2)
        with col2:
            submit_btn = st.button("🚀 Submit", key="smart_submit")
        
        if submit_btn:
            st.session_state.smart_attempts += 1
            target = st.session_state.smart_target
            
            if guess == target:
                # Calculate score based on difficulty and attempts
                base_score = ranges[difficulty] // 10
                bonus = max(base_score - st.session_state.smart_attempts, 1)
                total_score = base_score + bonus
                
                st.success(f"🎉 Brilliant! Found in {st.session_state.smart_attempts} attempts!")
                st.session_state.total_score += total_score
                add_xp(total_score)
                
                # Add to history
                st.session_state.game_history.append({
                    'game': 'Smart Number Hunt',
                    'score': total_score,
                    'time': datetime.now().strftime("%H:%M"),
                    'difficulty': difficulty
                })
                
                check_achievements("Number Guessing", total_score)
                st.session_state.smart_game_over = True
                st.balloons()
                
            else:
                # Generate smart hints
                diff = abs(guess - target)
                if diff > max_num * 0.5:
                    hint = "🌡️ You're in a completely different zone!"
                elif diff > max_num * 0.25:
                    hint = "🎯 Getting warmer, but still quite far!"
                elif diff > max_num * 0.1:
                    hint = "🔥 You're getting hot!"
                elif diff > max_num * 0.05:
                    hint = "🌋 Very hot! Almost there!"
                else:
                    hint = "🚨 Burning hot! So close!"
                
                direction = "📈 Go higher!" if guess < target else "📉 Go lower!"
                full_hint = f"{hint} {direction}"
                
                st.session_state.smart_hints.append(full_hint)
                st.warning(full_hint)
                
                # Mathematical hint every 5 attempts
                if st.session_state.smart_attempts % 5 == 0:
                    if target % 2 == 0:
                        st.info("🔢 Mathematical Hint: The number is even!")
                    else:
                        st.info("🔢 Mathematical Hint: The number is odd!")
    
    if st.session_state.smart_game_over:
        if st.button("🎮 New Challenge"):
            for key in ['smart_target', 'smart_attempts', 'smart_hints', 'smart_game_over']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

elif game_choice == "🎲 Quantum Dice":
    st.header("🎲 Quantum Dice - Multiverse Edition")
    
    # Game modes
    mode = st.radio("Select Game Mode:", 
                   ["🎯 Classic", "⚡ Speed Round", "🎰 Jackpot", "🌟 Cosmic"])
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        if st.button("🎲 Roll Quantum Dice!", key="quantum_roll"):
            # Multiple dice based on mode
            if mode == "🎯 Classic":
                dice_count = 2
                multiplier = 1
            elif mode == "⚡ Speed Round":
                dice_count = 3
                multiplier = 1.5
            elif mode == "🎰 Jackpot":
                dice_count = 4
                multiplier = 2
            else:  # Cosmic
                dice_count = 5
                multiplier = 3
            
            dice_results = [random.randint(1, 6) for _ in range(dice_count)]
            total = sum(dice_results)
            
            # Special combinations
            if len(set(dice_results)) == 1:  # All same
                bonus = 50
                message = f"🌟 QUANTUM SYNC! All {dice_results[0]}s!"
            elif len(set(dice_results)) == len(dice_results):  # All different
                bonus = 30
                message = "🌈 RAINBOW ROLL! All different!"
            elif dice_results.count(max(dice_results)) >= 3:  # Three of a kind
                bonus = 20
                message = f"🎯 TRIPLE POWER! Three {max(dice_results)}s!"
            else:
                bonus = 0
                message = f"🎲 Total: {total}"
            
            final_score = int((total + bonus) * multiplier)
            
            # Display results with animation
            st.success(f"{message}")
            st.markdown(f"### 🎲 Dice: {' | '.join(map(str, dice_results))}")
            st.markdown(f"### 🏆 Score: {final_score} points")
            
            if bonus > 0:
                st.balloons()
            
            st.session_state.total_score += final_score
            add_xp(final_score)
            
            # Add to history
            st.session_state.game_history.append({
                'game': 'Quantum Dice',
                'score': final_score,
                'time': datetime.now().strftime("%H:%M"),
                'mode': mode
            })
    
    with col2:
        st.markdown(f"""
        ### 🎮 Mode: {mode}
        **Dice Count:** {2 if mode == "🎯 Classic" else 3 if mode == "⚡ Speed Round" else 4 if mode == "🎰 Jackpot" else 5}
        
        **Multiplier:** {1 if mode == "🎯 Classic" else 1.5 if mode == "⚡ Speed Round" else 2 if mode == "🎰 Jackpot" else 3}x
        """)

elif game_choice == "🧠 Neural Memory":
    st.header("🧠 Neural Memory - Pattern Recognition")
    
    if 'neural_sequence' not in st.session_state:
        st.session_state.neural_sequence = []
        st.session_state.neural_level = 1
        st.session_state.neural_show = False
        st.session_state.neural_pattern_type = "numbers"
    
    # Pattern type selection
    pattern_type = st.selectbox("Pattern Type:", 
                               ["🔢 Numbers", "🎨 Colors", "🔤 Letters", "🎵 Sounds"])
    
    st.markdown(f"### Level: {st.session_state.neural_level}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🧠 Generate Neural Pattern"):
            sequence_length = 3 + st.session_state.neural_level
            
            if pattern_type == "🔢 Numbers":
                st.session_state.neural_sequence = [random.randint(1, 9) for _ in range(sequence_length)]
            elif pattern_type == "🎨 Colors":
                colors = ["🔴", "🟢", "🔵", "🟡", "🟣", "🟠"]
                st.session_state.neural_sequence = [random.choice(colors) for _ in range(sequence_length)]
            elif pattern_type == "🔤 Letters":
                letters = list("ABCDEFGHIJ")
                st.session_state.neural_sequence = [random.choice(letters) for _ in range(sequence_length)]
            else:  # Sounds
                sounds = ["🎵", "🎶", "🔔", "📯", "🥁", "🎺"]
                st.session_state.neural_sequence = [random.choice(sounds) for _ in range(sequence_length)]
            
            st.session_state.neural_show = True
    
    with col2:
        if st.button("🎯 Test Memory"):
            st.session_state.neural_show = False
    
    if st.session_state.neural_show and st.session_state.neural_sequence:
        st.success("🧠 Memorize this pattern:")
        if pattern_type == "🔢 Numbers":
            pattern_display = " → ".join(map(str, st.session_state.neural_sequence))
        else:
            pattern_display = " → ".join(st.session_state.neural_sequence)
        
        st.markdown(f"### {pattern_display}")
        
        # Auto-hide after 3 seconds
        time.sleep(0.1)  # Small delay for better UX
    
    if not st.session_state.neural_show and st.session_state.neural_sequence:
        user_input = st.text_input("Enter the pattern (space separated):")
        
        if st.button("🔍 Check Pattern"):
            try:
                if pattern_type == "🔢 Numbers":
                    user_pattern = list(map(int, user_input.split()))
                else:
                    user_pattern = user_input.split()
                
                if user_pattern == st.session_state.neural_sequence:
                    points = st.session_state.neural_level * 10
                    st.success(f"🎉 Perfect Neural Sync! +{points} points")
                    st.session_state.total_score += points
                    add_xp(points)
                    st.session_state.neural_level += 1
                    st.session_state.neural_sequence = []
                    
                    # Add to history
                    st.session_state.game_history.append({
                        'game': 'Neural Memory',
                        'score': points,
                        'time': datetime.now().strftime("%H:%M"),
                        'level': st.session_state.neural_level - 1
                    })
                    
                    check_achievements("Memory Test", points)
                    st.balloons()
                else:
                    st.error("❌ Pattern mismatch! Try again.")
                    correct_pattern = " ".join(map(str, st.session_state.neural_sequence))
                    st.info(f"Correct pattern: {correct_pattern}")
            except:
                st.error("Invalid input format!")

elif game_choice == "🎯 Rapid Fire Math":
    st.header("🎯 Rapid Fire Math - Speed Challenge")
    
    if 'math_streak' not in st.session_state:
        st.session_state.math_streak = 0
        st.session_state.math_timer = 60  # 60 seconds
        st.session_state.math_start_time = None
    
    # Difficulty selection
    difficulty = st.select_slider("Math Difficulty:", 
                                 options=["Easy", "Medium", "Hard", "Expert", "Insane"])
    
    if st.session_state.math_start_time is None:
        if st.button("🚀 Start Rapid Fire!"):
            st.session_state.math_start_time = time.time()
            st.rerun()
    else:
        elapsed = time.time() - st.session_state.math_start_time
        remaining = max(0, st.session_state.math_timer - elapsed)
        
        if remaining > 0:
            # Generate problem based on difficulty
            if difficulty == "Easy":
                a, b = random.randint(1, 10), random.randint(1, 10)
                op = random.choice(['+', '-'])
            elif difficulty == "Medium":
                a, b = random.randint(1, 20), random.randint(1, 20)
                op = random.choice(['+', '-', '*'])
            elif difficulty == "Hard":
                a, b = random.randint(1, 50), random.randint(1, 20)
                op = random.choice(['+', '-', '*', '/'])
            elif difficulty == "Expert":
                a, b = random.randint(1, 100), random.randint(1, 50)
                op = random.choice(['+', '-', '*', '/'])
            else:  # Insane
                a, b = random.randint(1, 200), random.randint(1, 100)
                op = random.choice(['+', '-', '*', '/', '**'])
            
            if op == '/' and b != 0:
                a = a * b  # Ensure clean division
            elif op == '**':
                a, b = random.randint(2, 10), random.randint(2, 4)
            
            if 'current_problem' not in st.session_state:
                st.session_state.current_problem = (a, b, op)
            
            a, b, op = st.session_state.current_problem
            
            # Calculate correct answer
            if op == '+':
                correct = a + b
            elif op == '-':
                correct = a - b
            elif op == '*':
                correct = a * b
            elif op == '/':
                correct = a // b
            else:  # **
                correct = a ** b
            
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.markdown(f"### {a} {op} {b} = ?")
            with col2:
                st.metric("⏱️ Time", f"{remaining:.1f}s")
            with col3:
                st.metric("🔥 Streak", st.session_state.math_streak)
            
            answer = st.number_input("Answer:", value=0, key=f"math_{time.time()}")
            
            if st.button("✅ Submit"):
                if answer == correct:
                    st.session_state.math_streak += 1
                    points = st.session_state.math_streak * (difficulty == "Easy" and 1 or 
                                                           difficulty == "Medium" and 2 or
                                                           difficulty == "Hard" and 3 or
                                                           difficulty == "Expert" and 5 or 10)
                    st.success(f"🎯 Correct! +{points} points")
                    st.session_state.total_score += points
                else:
                    st.error(f"❌ Wrong! Answer was {correct}")
                    st.session_state.math_streak = 0
                
                del st.session_state.current_problem
                st.rerun()
        else:
            # Time's up!
            final_score = st.session_state.math_streak * 10
            st.success(f"⏰ Time's Up! Final Score: {final_score}")
            
            # Add to history
            st.session_state.game_history.append({
                'game': 'Rapid Fire Math',
                'score': final_score,
                'time': datetime.now().strftime("%H:%M"),
                'streak': st.session_state.math_streak
            })
            
            add_xp(final_score)
            check_achievements("Quick Math", final_score, 60)
            
            # Reset
            st.session_state.math_start_time = None
            st.session_state.math_streak = 0
            
            if st.button("🔄 Play Again"):
                st.rerun()

elif game_choice == "🎨 Color Memory":
    st.header("🎨 Color Memory - Visual Challenge")
    
    if 'color_grid' not in st.session_state:
        st.session_state.color_grid_size = 3
        st.session_state.color_sequence = []
        st.session_state.color_show_time = 3
        st.session_state.color_level = 1
    
    st.markdown(f"### Level: {st.session_state.color_level}")
    
    colors = ["🔴", "🟢", "🔵", "🟡", "🟣", "🟠", "⚫", "⚪"]
    
    if st.button("🎨 Generate Color Pattern"):
        grid_size = min(3 + st.session_state.color_level // 2, 6)
        pattern_length = 3 + st.session_state.color_level
        st.session_state.color_sequence = [random.choice(colors) for _ in range(pattern_length)]
        
        # Show pattern
        st.success("🧠 Memorize this color sequence:")
        cols = st.columns(len(st.session_state.color_sequence))
        for i, color in enumerate(st.session_state.color_sequence):
            with cols[i]:
                st.markdown(f"## {color}")
        
        # Auto-hide after showing
        with st.spinner("Memorizing time..."):
            time.sleep(st.session_state.color_show_time)
    
    if st.session_state.color_sequence:
        st.markdown("### 🎯 Recreate the sequence:")
        
        # Create input grid
        cols = st.columns(len(st.session_state.color_sequence))
        user_sequence = []
        
        for i in range(len(st.session_state.color_sequence)):
            with cols[i]:
                selected = st.selectbox(f"Position {i+1}", colors, key=f"color_{i}")
                user_sequence.append(selected)
        
        if st.button("🔍 Check Color Sequence"):
            if user_sequence == st.session_state.color_sequence:
                points = st.session_state.color_level * 15
                st.success(f"🌈 Perfect Color Memory! +{points} points")
                st.session_state.total_score += points
                add_xp(points)
                st.session_state.color_level += 1
                st.session_state.color_sequence = []
                st.balloons()
                
                # Add to history
                st.session_state.game_history.append({
                    'game': 'Color Memory',
                    'score': points,
                    'time': datetime.now().strftime("%H:%M"),
                    'level': st.session_state.color_level - 1
                })
            else:
                st.error("❌ Color sequence incorrect!")
                st.info(f"Correct: {' '.join(st.session_state.color_sequence)}")

elif game_choice == "🔤 Word Scramble":
    st.header("🔤 Word Scramble - Language Challenge")
    
    # Word categories
    word_categories = {
        "🐾 Animals": ["elephant", "giraffe", "penguin", "butterfly", "crocodile"],
        "🌍 Countries": ["pakistan", "australia", "germany", "brazil", "japan"],
        "🍎 Food": ["pizza", "burger", "chocolate", "sandwich", "spaghetti"],
        "💻 Technology": ["computer", "internet", "software", "database", "algorithm"],
        "🎮 Gaming": ["streamlit", "python", "coding", "developer", "programming"]
    }
    
    category = st.selectbox("Choose Category:", list(word_categories.keys()))
    
    if 'scramble_word' not in st.session_state:
        st.session_state.scramble_word = None
        st.session_state.scramble_attempts = 0
    
    if st.button("🎲 Get New Word"):
        original_word = random.choice(word_categories[category])
        scrambled = ''.join(random.sample(original_word, len(original_word)))
        st.session_state.scramble_word = (original_word, scrambled)
        st.session_state.scramble_attempts = 0
    
    if st.session_state.scramble_word:
        original, scrambled = st.session_state.scramble_word
        
        st.markdown(f"### 🔤 Unscramble: **{scrambled.upper()}**")
        st.markdown(f"**Category:** {category}")
        st.markdown(f"**Length:** {len(original)} letters")
        
        guess = st.text_input("Your answer:").lower()
        
        if st.button("✅ Submit Word"):
            st.session_state.scramble_attempts += 1
            
            if guess == original:
                points = max(20 - st.session_state.scramble_attempts * 2, 5)
                st.success(f"🎉 Correct! '{original.title()}' in {st.session_state.scramble_attempts} attempts!")
                st.session_state.total_score += points
                add_xp(points)
                
                # Add to history
                st.session_state.game_history.append({
                    'game': 'Word Scramble',
                    'score': points,
                    'time': datetime.now().strftime("%H:%M"),
                    'word': original
                })
                
                st.session_state.scramble_word = None
                st.balloons()
            else:
                st.error(f"❌ Try again! Attempt {st.session_state.scramble_attempts}")
                
                # Give hints after 3 attempts
                if st.session_state.scramble_attempts >= 3:
                    st.info(f"💡 Hint: Starts with '{original[0].upper()}'")

elif game_choice == "📊 Analytics Hub":
    st.header("📊 Advanced Analytics Hub")
    
    # Performance Analytics
    if st.session_state.game_history:
        df = pd.DataFrame(st.session_state.game_history)
        
        # Game performance by type
        col1, col2 = st.columns(2)
        
        with col1:
            game_scores = df.groupby('game')['score'].agg(['mean', 'sum', 'count']).round(2)
            fig_bar = px.bar(game_scores, x=game_scores.index, y='sum',
                           title='🏆 Total Score by Game Type')
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            fig_pie = px.pie(df, names='game', values='score',
                           title='📊 Score Distribution')
            st.plotly_chart(fig_pie, use_container_width=True)
        
        # Time-based analysis
        df['hour'] = pd.to_datetime(df['time'], format='%H:%M').dt.hour
        hourly_performance = df.groupby('hour')['score'].mean()
        
        fig_line = px.line(x=hourly_performance.index, y=hourly_performance.values,
                          title='⏰ Performance by Hour of Day')
        st.plotly_chart(fig_line, use_container_width=True)
        
        # Detailed stats table
        st.subheader("📈 Detailed Statistics")
        st.dataframe(game_scores, use_container_width=True)
        
        # Achievement showcase
        st.subheader("🏅 Achievement Gallery")
        if st.session_state.achievements_unlocked:
            achievement_cols = st.columns(min(len(st.session_state.achievements_unlocked), 4))
            for i, achievement in enumerate(st.session_state.achievements_unlocked):
                with achievement_cols[i % 4]:
                    st.success(achievement)
        else:
            st.info("🎯 Play games to unlock achievements!")
    
    else:
        st.info("🎮 Play some games to see your analytics!")

# Footer with advanced stats
st.markdown("---")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="score-display">
        🏆 Total Score<br><strong>{st.session_state.total_score}</strong>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="score-display">
        📊 Level<br><strong>{st.session_state.user_profile['level']}</strong>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="score-display">
        ⚡ XP<br><strong>{st.session_state.user_profile['xp']}</strong>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="score-display">
        🎮 Games<br><strong>{len(st.session_state.game_history)}</strong>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="score-display">
        🏅 Achievements<br><strong>{len(st.session_state.achievements_unlocked)}</strong>
    </div>
    """, unsafe_allow_html=True)