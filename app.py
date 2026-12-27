
from PIL import Image
import base64
from pathlib import Path
import streamlit as st
import numpy as np
import plotly.graph_objects as go

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="MATHSPACE | Linear Algebra",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# PLAYFUL TECH CSS
# =====================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Nunito:wght@400;600;700;800;900&display=swap');

.stApp {
    background: #F7F3FF;
    color: #302344;
    font-family: 'Nunito', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 2px solid #EDE5FF;
}

[data-testid="stSidebar"] h1 {
    color: #7C3AED !important;
    font-family: 'Fredoka', sans-serif !important;
}

[data-testid="stSidebar"] p {
    color: #766B88;
}

.main .block-container {
    max-width: 1250px;
    padding: 2.2rem 2rem 3rem;
}

h1, h2, h3 {
    font-family: 'Fredoka', sans-serif !important;
    color: #302344 !important;
}

p, label {
    font-family: 'Nunito', sans-serif;
}

.hero {
    background: linear-gradient(120deg, #8B5CF6, #B477F5, #FF8BA7);
    padding: 36px;
    border-radius: 28px;
    margin-bottom: 30px;
    box-shadow: 0 10px 25px #8B5CF626;
}

.hero h1 {
    color: white !important;
    font-size: 40px;
    font-weight: 700;
}

.hero p {
    color: white !important;
    font-size: 16px;
}

.eyebrow {
    color: #FDE68A !important;
    font-weight: 900;
    letter-spacing: 2px;
    font-size: 12px;
}

.feature-card {
    padding: 25px;
    border-radius: 23px;
    min-height: 190px;
    margin-bottom: 15px;
}

.pink-card {
    background: #FFE5EF;
    border: 2px solid #FFC8DC;
}

.mint-card {
    background: #DDF7EC;
    border: 2px solid #B8EBD5;
}

.yellow-card {
    background: #FFF1CD;
    border: 2px solid #FFE09A;
}

.feature-card h3 {
    margin-top: 10px;
}

.feature-card p {
    color: #64566F;
}

.input-card {
    background: white;
    border: 2px solid #EDE5FF;
    padding: 20px;
    border-radius: 22px;
    margin-bottom: 12px;
}

.result-card {
    background: linear-gradient(120deg, #F0E7FF, #FFE5EF);
    border: 2px solid #D9C4FF;
    border-radius: 23px;
    padding: 25px;
    margin: 15px 0;
}

.result-value {
    color: #7C3AED;
    font-family: 'Fredoka', sans-serif;
    font-size: 38px;
    font-weight: 700;
}

.section-label {
    color: #8B5CF6 !important;
    font-size: 12px;
    font-weight: 900;
    letter-spacing: 2px;
    margin-top: 20px;
}

div.stButton > button {
    background: #8B5CF6;
    color: white !important;
    border: none;
    border-radius: 15px;
    padding: 13px;
    font-weight: 900;
    font-family: 'Nunito', sans-serif;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: #7343DB;
    transform: translateY(-2px);
    box-shadow: 0 6px 15px #8B5CF644;
}

div[data-testid="stNumberInput"] input {
    background: white;
    color: #302344;
    border: 2px solid #E5D9FF;
    border-radius: 12px;
}

div[data-baseweb="select"] > div {
    background: white;
    border-color: #E5D9FF;
    border-radius: 12px;
}

[data-testid="stMetric"] {
    background: white;
    border: 2px solid #EDE5FF;
    padding: 18px;
    border-radius: 18px;
}

[data-testid="stMetricValue"] {
    color: #8B5CF6 !important;
}

[data-testid="stRadio"] label {
    font-weight: 800;
}

hr {
    border-color: #E9DFFF;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown("# 💜 MATHSPACE")
    st.caption("SMART MATH, FUN EXPERIENCE")

    st.divider()

    st.markdown("### ✨ Navigation")

    menu = st.radio(
        "Choose your destination",
        [
            "Home",
            "📐 Vector Operations",
            "🪄 Geometric Transformations"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 💡 Your Math Playground")
    st.caption("Learn • Calculate • Visualize")

    st.markdown("---")
    st.caption("LINEAR ALGEBRA PROJECT")
    st.caption("Made with 💜 by our team")


# =====================================
# HOMEPAGE
# =====================================

if menu == "Home":


    st.markdown("""
        <div style="padding: 15px 0 30px 0;">
            <p style="color:#9875e8; font-weight:700; letter-spacing:3px;">
                WELCOME TO MATHSPACE
            </p>
            <h1 style="font-size:42px; color:#30264a;">
                Explore Mathematics 💜
            </h1>
            <p style="font-size:18px; color:#85818f;">
                Smart Math, Fun Experience. Learn, calculate, and visualize linear algebra.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # FEATURE CARDS
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
            <div style="
                background:#f3edff;
                padding:28px;
                border-radius:22px;
                min-height:280px;
                border:1px solid #e5dafa;
            ">
                <h1>📐</h1>
                <h2 style="color:#392b60;">
                    Vector Operations and Visualization
                </h2>
                <p style="font-size:16px; color:#625b70;">
                    Enter 2D or 3D vectors and explore eight operations
                    with formulas, step-by-step calculations,
                    and interactive visualization.
                </p>
                <br>
                <b style="color:#8660d8;">
                    8 Vector Operations
                </b>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div style="
                background:#fceefa;
                padding:28px;
                border-radius:22px;
                min-height:280px;
                border:1px solid #f0dced;
            ">
                <h1>🪄</h1>
                <h2 style="color:#392b60;">
                    Geometric Transformations
                </h2>
                <p style="font-size:16px; color:#625b70;">
                    Upload an image and apply rotation, scaling,
                    reflection, shearing, or translation,
                    with the corresponding transformation matrix.
                </p>
                <br>
                <b style="color:#c16da9;">
                    5 Geometric Transformations
                </b>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # VECTOR OPERATIONS
    st.markdown("""
        <h2 style="color:#392b60;">Eight Vector Operations</h2>
        <p style="color:#9991a5;">Explore the available vector calculations.</p>
    """, unsafe_allow_html=True)

    vector_operations = [
        "Vector Addition",
        "Vector Subtraction",
        "Scalar Multiplication",
        "Dot Product",
        "Cross Product",
        "Vector Magnitude",
        "Angle Between Two Vectors",
        "Vector Projection"
    ]

    st.markdown("""
        <style>
        .feature-chip {
            display:inline-block;
            background:#faf8ff;
            border:1px solid #e5dcf5;
            border-radius:30px;
            padding:11px 19px;
            margin:5px 5px 5px 0;
            color:#493b68;
            font-size:15px;
        }
        </style>
    """, unsafe_allow_html=True)

    chips = "".join(
        f'<span class="feature-chip">{operation}</span>'
        for operation in vector_operations
    )

    st.markdown(chips, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # GEOMETRIC TRANSFORMATIONS
    st.markdown("""
        <h2 style="color:#392b60;">Five Geometric Transformations</h2>
        <p style="color:#9991a5;">Discover how matrices transform images.</p>
    """, unsafe_allow_html=True)

    transformations = [
        "Rotation",
        "Scaling",
        "Reflection",
        "Shearing",
        "Translation"
    ]

    chips = "".join(
        f'<span class="feature-chip">{item}</span>'
        for item in transformations
    )

    st.markdown(chips, unsafe_allow_html=True)

    # OUR TEAM
    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
        <h2 style="color:#392b60;">Meet Our Team 💜</h2>
        <p style="color:#9991a5;">The people behind MATHSPACE.</p>
    """, unsafe_allow_html=True)

    team = [
        {
            "name": "Simanjutak Geovani",
            "major": "Industrial Engineering",
            "batch": "2025",
            "class": "4",
            "student_id": "004202500141",
            "photo": "assets/anggota1.jpeg"
        },
        {
            "name": "Nadya Karmellya",
            "major": "Industrial Engineering",
            "batch": "2025",
            "class": "4",
            "student_id": "004202500049",
            "photo": "assets/anggota2.jpeg"
        },
        {
            "name": "Dahayu Setya Taraka",
            "major": "Industrial Engineering",
            "batch": "2025",
            "class": "4",
            "student_id": "004202500062",
            "photo": "assets/anggota3.jpeg"
        }
    ]

    cols = st.columns(3)

    for i, member in enumerate(team):
        with cols[i]:
            st.image(member["photo"], use_container_width=True)

            st.markdown(f"""
                <div style="
                    background:#f3eaff;
                    padding:18px;
                    border-radius:15px;
                    text-align:center;
                    margin-bottom:20px;
                ">
                    <h3 style="color:#392b60;">
                        {member['name']}
                    </h3>
                    <p>{member['major']}</p>
                    <p>Batch: {member['batch']}</p>
                    <p>Class: {member['class']}</p>
                    <p>Student ID: {member['student_id']}</p>
                </div>
            """, unsafe_allow_html=True)


# =====================================
# VECTOR OPERATIONS
# =====================================

elif menu == "📐 Vector Operations":


    st.markdown("""
    <div class="hero">
        <p class="eyebrow">VECTOR LAB / INTERACTIVE CALCULATOR</p>
        <h1>Let's play with vectors! 📐</h1>
        <p>Explore vector mathematics through interactive calculations and visualizations.</p>
    </div>
    """, unsafe_allow_html=True)

    # 1. SELECT OPERATION
    st.markdown('<p class="section-label">01 / SELECT OPERATION</p>',
                unsafe_allow_html=True)

    operations = [
        "Vector Addition",
        "Vector Subtraction",
        "Scalar Multiplication",
        "Dot Product",
        "Cross Product",
        "Vector Magnitude",
        "Angle Between Two Vectors",
        "Vector Projection"
    ]

    operation = st.selectbox(
        "Choose your calculation",
        operations
    )

    dimension = st.radio(
        "Vector dimension",
        ["2D", "3D"],
        horizontal=True
    )

    dim = 2 if dimension == "2D" else 3

    # 2. VECTOR INPUTS
    st.markdown('<p class="section-label">02 / ENTER YOUR VECTORS</p>',
                unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        with st.container(border=True):
            st.markdown("### 🔵 Vector A")
            st.caption("Your first vector")

            ax = st.number_input("A - X", value=2.0, key="va_x")
            ay = st.number_input("A - Y", value=3.0, key="va_y")

            if dim == 3:
                az = st.number_input("A - Z", value=1.0, key="va_z")
            else:
                az = 0.0

    with col_b:
        with st.container(border=True):
            st.markdown("### 🩷 Vector B")
            st.caption("Your second vector")

            bx = st.number_input("B - X", value=1.0, key="vb_x")
            by = st.number_input("B - Y", value=4.0, key="vb_y")

            if dim == 3:
                bz = st.number_input("B - Z", value=2.0, key="vb_z")
            else:
                bz = 0.0

    A = np.array([ax, ay, az][:dim], dtype=float)
    B = np.array([bx, by, bz][:dim], dtype=float)

    # SPECIAL INPUTS
    scalar = 2.0

    if operation == "Scalar Multiplication":
        st.markdown('<p class="section-label">03 / SCALAR INPUT</p>',
                    unsafe_allow_html=True)

        scalar = st.number_input(
            "Enter scalar value (k)",
            value=2.0,
            key="scalar_value"
        )

    if operation == "Vector Magnitude":
        magnitude_target = st.selectbox(
            "Choose vector",
            ["Vector A", "Vector B"]
        )

    # 3. CALCULATION
    st.markdown("")

    calculate = st.button(
        "✨ Calculate Result",
        use_container_width=True
    )

    if calculate:

        result = None
        formula = ""
        explanation = ""
        result_label = "RESULT"

        if operation == "Vector Addition":
            result = A + B
            formula = r"A+B=(a_x+b_x,\ a_y+b_y)"
            explanation = "The corresponding components of both vectors are added."
            result_label = "RESULTANT VECTOR"

        elif operation == "Vector Subtraction":
            result = A - B
            formula = r"A-B=(a_x-b_x,\ a_y-b_y)"
            explanation = "Each component of Vector B is subtracted from Vector A."
            result_label = "DIFFERENCE VECTOR"

        elif operation == "Scalar Multiplication":
            result = scalar * A
            formula = r"kA=(ka_x,\ ka_y)"
            explanation = "Every component of Vector A is multiplied by the scalar."
            result_label = "SCALED VECTOR"

        elif operation == "Dot Product":
            result = np.dot(A, B)
            formula = r"A\cdot B=\sum_{i=1}^{n}a_ib_i"
            explanation = "Multiply corresponding components and add their products."
            result_label = "DOT PRODUCT"

        elif operation == "Cross Product":
            if dim == 2:
                result = A[0] * B[1] - A[1] * B[0]
                formula = r"A\times B=a_xb_y-a_yb_x"
                explanation = "In 2D, the cross product is represented by its signed Z component."
                result_label = "Z COMPONENT OF CROSS PRODUCT"
            else:
                result = np.cross(A, B)
                formula = r"A\times B="
                explanation = "The cross product produces a vector perpendicular to both input vectors."
                result_label = "CROSS PRODUCT VECTOR"

        elif operation == "Vector Magnitude":
            target = A if magnitude_target == "Vector A" else B
            result = np.linalg.norm(target)
            formula = r"\|A\|=\sqrt{a_x^2+a_y^2+\cdots+a_n^2}"
            explanation = "The magnitude measures the length of a vector."
            result_label = "VECTOR MAGNITUDE"

        elif operation == "Angle Between Two Vectors":
            denominator = np.linalg.norm(A) * np.linalg.norm(B)

            if denominator == 0:
                st.error("Angle cannot be calculated for a zero vector.")
                st.stop()

            cosine = np.clip(np.dot(A, B) / denominator, -1.0, 1.0)
            result = np.degrees(np.arccos(cosine))
            formula = r"\theta=\cos^{-1}\left(\frac{A\cdot B}{\|A\|\|B\|}\right)"
            explanation = "The angle is calculated using the dot product and the magnitudes of both vectors."
            result_label = "ANGLE BETWEEN VECTORS"

        elif operation == "Vector Projection":
            denominator = np.dot(B, B)

            if denominator == 0:
                st.error("Projection onto a zero vector is undefined.")
                st.stop()

            result = (np.dot(A, B) / denominator) * B
            formula = r"\mathrm{proj}_B A=\frac{A\cdot B}{B\cdot B}B"
            explanation = "The projection shows the component of Vector A in the direction of Vector B."
            result_label = "PROJECTED VECTOR"

        # 4. DISPLAY RESULT
        st.markdown('<p class="section-label">04 / YOUR RESULT</p>',
                    unsafe_allow_html=True)

        if isinstance(result, np.ndarray):
            result_text = "(" + ", ".join(
                f"{x:.2f}" for x in result
            ) + ")"
        elif operation == "Angle Between Two Vectors":
            result_text = f"{result:.2f}°"
        elif operation == "Cross Product":
            result_text = f"{result:.2f}"
        else:
            result_text = f"{result:.2f}"

        st.markdown(f"""
        <div class="result-card">
            <p style="color:#8B5CF6;font-weight:900;">
            ✨ {result_label}
            </p>
            <div class="result-value">{result_text}</div>
            <p style="color:#64566F;">Calculation completed successfully!</p>
        </div>
        """, unsafe_allow_html=True)

        # 5. VECTOR SUMMARY
        c1, c2 = st.columns(2)

        with c1:
            st.metric("🔵 Magnitude of A", f"{np.linalg.norm(A):.2f}")

        with c2:
            st.metric("🩷 Magnitude of B", f"{np.linalg.norm(B):.2f}")

        # 6. VISUALIZATION
        st.markdown('<p class="section-label">05 / VECTOR VISUALIZATION</p>',
                    unsafe_allow_html=True)

        if dim == 2:

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=[0, A[0]], y=[0, A[1]],
                mode="lines+markers",
                name="Vector A",
                line=dict(color="#8B5CF6", width=4),
                marker=dict(size=11)
            ))

            fig.add_trace(go.Scatter(
                x=[0, B[0]], y=[0, B[1]],
                mode="lines+markers",
                name="Vector B",
                line=dict(color="#FF8BA7", width=4),
                marker=dict(size=11)
            ))

            if isinstance(result, np.ndarray) and len(result) == 2:
                if operation != "Vector Magnitude":
                    fig.add_trace(go.Scatter(
                        x=[0, result[0]], y=[0, result[1]],
                        mode="lines+markers",
                        name="Result",
                        line=dict(color="#24BFA0", width=4, dash="dash"),
                        marker=dict(size=11)
                    ))

            if operation == "Vector Magnitude":
                fig.update_layout(title=f"Magnitude of {magnitude_target}")

            fig.update_layout(
                template="plotly_white",
                paper_bgcolor="white",
                plot_bgcolor="#FAF8FF",
                font=dict(family="Nunito", color="#302344"),
                xaxis=dict(title="X Axis", zeroline=True, gridcolor="#EDE5FF"),
                yaxis=dict(title="Y Axis", zeroline=True, gridcolor="#EDE5FF",
                           scaleanchor="x", scaleratio=1),
                height=480,
                legend=dict(orientation="h", y=-0.2)
            )

            st.plotly_chart(fig, use_container_width=True)

        else:

            fig = go.Figure()

            for vector, name, color in [
                (A, "Vector A", "#8B5CF6"),
                (B, "Vector B", "#FF8BA7")
            ]:
                fig.add_trace(go.Scatter3d(
                    x=[0, vector[0]],
                    y=[0, vector[1]],
                    z=[0, vector[2]],
                    mode="lines+markers",
                    name=name,
                    line=dict(color=color, width=6),
                    marker=dict(size=5)
                ))

            if isinstance(result, np.ndarray) and result.shape == (3,):
                if operation != "Vector Magnitude":
                    fig.add_trace(go.Scatter3d(
                        x=[0, result[0]],
                        y=[0, result[1]],
                        z=[0, result[2]],
                        mode="lines+markers",
                        name="Result",
                        line=dict(color="#24BFA0", width=6),
                        marker=dict(size=5)
                    ))

            fig.update_layout(
                title="3D Vector Visualization",
                template="plotly_white",
                paper_bgcolor="white",
                scene=dict(
                    xaxis_title="X",
                    yaxis_title="Y",
                    zaxis_title="Z",
                    bgcolor="#FAF8FF"
                ),
                height=500
            )

            st.plotly_chart(fig, use_container_width=True)

        # 7. LEARN THE FORMULA
        st.markdown('<p class="section-label">06 / LEARN THE MATHEMATICS</p>',
                    unsafe_allow_html=True)

        with st.expander("📚 Understand the formula and calculation"):

            st.markdown("### Mathematical Formula")
            st.latex(formula)

            st.markdown("### Explanation")
            st.write(explanation)

            st.markdown("### Input Vectors")
            st.write(f"Vector A = {A}")
            st.write(f"Vector B = {B}")

            st.success(f"Final result: {result_text}")



# =====================================
# GEOMETRIC TRANSFORMATIONS - MATRIX MAGIC
# =====================================

elif menu == "🪄 Geometric Transformations":

    st.markdown("""
    <div class="hero">
        <p class="eyebrow">MATRIX MAGIC / GEOMETRIC PLAYGROUND</p>
        <h1>Transform your world! 🪄</h1>
        <p>Upload your image and explore geometric transformations using matrices.</p>
    </div>
    """, unsafe_allow_html=True)

    # 01 UPLOAD IMAGE
    st.markdown(
        '<p class="section-label">01 / UPLOAD YOUR IMAGE</p>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose an image (PNG, JPG, JPEG)",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file is not None:

        original_image = Image.open(uploaded_file).convert("RGBA")
        width, height = original_image.size

        # 02 SELECT TRANSFORMATION
        st.markdown(
            '<p class="section-label">02 / SELECT TRANSFORMATION</p>',
            unsafe_allow_html=True
        )

        transformations = [
            "Translation",
            "Rotation",
            "Scaling",
            "Reflection",
            "Shearing"
        ]

        transformation = st.selectbox(
            "Choose transformation",
            transformations
        )

        # 03 ADJUST PARAMETERS
        st.markdown(
            '<p class="section-label">03 / ADJUST PARAMETERS</p>',
            unsafe_allow_html=True
        )

        # Initialize transformation matrix
        A = np.eye(3)

        if transformation == "Translation":

            col1, col2 = st.columns(2)

            with col1:
                tx = st.slider("Move horizontally (Tx)", -300, 300, 50)

            with col2:
                ty = st.slider("Move vertically (Ty)", -300, 300, 50)

            A = np.array([
                [1, 0, tx],
                [0, 1, ty],
                [0, 0, 1]
            ])

        elif transformation == "Rotation":

            angle = st.slider("Rotation angle (degrees)", -180, 180, 45)

            theta = np.radians(angle)

            A = np.array([
                [np.cos(theta), -np.sin(theta), 0],
                [np.sin(theta), np.cos(theta), 0],
                [0, 0, 1]
            ])

        elif transformation == "Scaling":

            col1, col2 = st.columns(2)

            with col1:
                sx = st.slider("Scale horizontally (Sx)", 0.1, 3.0, 1.5, 0.1)

            with col2:
                sy = st.slider("Scale vertically (Sy)", 0.1, 3.0, 1.5, 0.1)

            A = np.array([
                [sx, 0, 0],
                [0, sy, 0],
                [0, 0, 1]
            ])

        elif transformation == "Reflection":

            axis = st.selectbox(
                "Choose reflection axis",
                ["X-axis", "Y-axis", "Both axes"]
            )

            if axis == "X-axis":
                A = np.array([
                    [1, 0, 0],
                    [0, -1, 0],
                    [0, 0, 1]
                ])

            elif axis == "Y-axis":
                A = np.array([
                    [-1, 0, 0],
                    [0, 1, 0],
                    [0, 0, 1]
                ])

            else:
                A = np.array([
                    [-1, 0, 0],
                    [0, -1, 0],
                    [0, 0, 1]
                ])

        elif transformation == "Shearing":

            col1, col2 = st.columns(2)

            with col1:
                shx = st.slider("Horizontal shear (Shx)", -2.0, 2.0, 0.5, 0.1)

            with col2:
                shy = st.slider("Vertical shear (Shy)", -2.0, 2.0, 0.0, 0.1)

            A = np.array([
                [1, shx, 0],
                [shy, 1, 0],
                [0, 0, 1]
            ])

        # 04 TRANSFORMATION MATRIX
        st.markdown(
            '<p class="section-label">04 / TRANSFORMATION RESULTS</p>',
            unsafe_allow_html=True
        )

        # Apply transformation around image center
        cx = width / 2
        cy = height / 2

        T1 = np.array([
            [1, 0, -cx],
            [0, 1, -cy],
            [0, 0, 1]
        ])

        T2 = np.array([
            [1, 0, cx],
            [0, 1, cy],
            [0, 0, 1]
        ])

        M = T2 @ A @ T1

        st.markdown("### 💜 Transformation Matrix")

        st.dataframe(
            M,
            hide_index=True,
            use_container_width=True
        )

        # Apply matrix to image using inverse mapping
        inverse_matrix = np.linalg.inv(M)

        affine_parameters = (
            inverse_matrix[0, 0],
            inverse_matrix[0, 1],
            inverse_matrix[0, 2],
            inverse_matrix[1, 0],
            inverse_matrix[1, 1],
            inverse_matrix[1, 2]
        )

        transformed_image = original_image.transform(
            (width, height),
            Image.Transform.AFFINE,
            affine_parameters,
            resample=Image.Resampling.BICUBIC,
            fillcolor=(255, 255, 255, 0)
        )

        # 05 VISUALIZATION
        st.markdown(
            '<p class="section-label">05 / VISUALIZATION</p>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Original Image")
            st.image(original_image, width="stretch")

        with col2:
            st.markdown("### Transformed Image")
            st.image(transformed_image, width="stretch")

        # Download result
        import io

        buffer = io.BytesIO()
        transformed_image.save(buffer, format="PNG")

        st.download_button(
            label="⬇️ Download Transformed Image",
            data=buffer.getvalue(),
            file_name="mathspace_transformed.png",
            mime="image/png"
        )

    else:
        st.info("Please upload an image to start exploring geometric transformations!")
