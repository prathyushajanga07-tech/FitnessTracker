import streamlit as st

from database import add_workout, get_workouts

# ---------------- Login Check ----------------

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.stop()

st.title("🏋 Workout Tracker")

st.write("Log today's workout.")

# ---------------- Form ----------------

exercise = st.text_input("Exercise")

col1, col2 = st.columns(2)

with col1:
    sets = st.number_input("Sets", min_value=1, value=3)

with col2:
    reps = st.number_input("Reps", min_value=1, value=10)

duration = st.number_input("Duration (minutes)", min_value=1)

calories = st.number_input("Calories Burned", min_value=0)

if st.button("💾 Save Workout"):

    add_workout(
        st.session_state.user["id"],
        exercise,
        sets,
        reps,
        duration,
        calories
    )

    st.success("Workout Saved Successfully! 🎉")

# ---------------- History ----------------

st.divider()

st.subheader("📋 Workout History")

workouts = get_workouts(st.session_state.user["id"])

if workouts:

    for workout in workouts:

        with st.container():

            st.markdown(f"### 💪 {workout['exercise']}")

            st.write(f"**Sets:** {workout['sets']}")

            st.write(f"**Reps:** {workout['reps']}")

            st.write(f"**Duration:** {workout['duration']} mins")

            st.write(f"**Calories:** {workout['calories']} kcal")

            st.caption(workout["date"])

            st.divider()

else:

    st.info("No workouts added yet.")