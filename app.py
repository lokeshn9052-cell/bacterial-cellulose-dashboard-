import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Dual-Waste Bacterial Cellulose Dashboard", page_icon="🧫", layout="wide")

st.title("🧫 Dual-Waste Bioconversion System")
st.subheader("Microbial Cellulose Production Using Temple Flower Waste and Discarded Tender Coconut Water")
st.caption("Capstone software demonstration • Enter your own measured values before treating outputs as experimental results.")

with st.sidebar:
    st.header("Project inputs")
    st.write("Edit these values to match your laboratory notebook.")
    flower_ph = st.number_input("Flower extract pH", 0.0, 14.0, 5.5, 0.1)
    coconut_ph = st.number_input("Coconut water pH", 0.0, 14.0, 4.8, 0.1)
    flower_brix = st.number_input("Flower extract (°Brix)", 0.0, 50.0, 2.0, 0.1)
    coconut_brix = st.number_input("Coconut water (°Brix)", 0.0, 50.0, 4.0, 0.1)
    culture_volume_ml = st.number_input("Culture volume (mL)", 1.0, 5000.0, 100.0, 1.0)
    wet_g = st.number_input("Wet cellulose mass (g)", 0.0, 5000.0, 18.5, 0.05)
    dry_g = st.number_input("Dry cellulose mass (g)", 0.0, 5000.0, 1.25, 0.05)
    st.divider()
    st.caption("The initial values are transcribed from the supplied presentation. Verify them against original lab records.")

tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard & graphs", "🔬 Process demonstration", "🧮 Calculations", "📝 Analysis"])

with tab1:
    st.markdown("### Substrate characterization")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Flower extract pH", f"{flower_ph:.1f}")
    c2.metric("Coconut water pH", f"{coconut_ph:.1f}")
    c3.metric("Flower extract", f"{flower_brix:.1f} °Brix")
    c4.metric("Coconut water", f"{coconut_brix:.1f} °Brix")
    sub = pd.DataFrame({
        "Substrate": ["Flower extract", "Tender coconut water"],
        "pH": [flower_ph, coconut_ph],
        "Soluble sugar (°Brix)": [flower_brix, coconut_brix]
    })
    left, right = st.columns(2)
    with left:
        fig = px.bar(sub, x="Substrate", y="pH", color="Substrate", title="pH comparison", text="pH")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.bar(sub, x="Substrate", y="Soluble sugar (°Brix)", color="Substrate",
                     title="Soluble sugar comparison", text="Soluble sugar (°Brix)")
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Five-day fermentation observation log")
    default = pd.DataFrame({
        "Day": [0, 1, 2, 3, 4, 5],
        "Observation": ["Initial medium and inoculation", "Slightly cloudy; thin white film",
                        "White surface patches", "Thin white pellicle formed",
                        "White pellicle thickening", "Thick white gelatinous pellicle"],
        "Pellicle score (0–5)": [0, 1, 2, 3, 4, 5]
    })
    st.info("The score is a visual demonstration scale, not a measured cellulose mass. Replace observations and scores with your actual records.")
    edited = st.data_editor(default, use_container_width=True, num_rows="dynamic")
    fig = px.line(edited, x="Day", y="Pellicle score (0–5)", markers=True,
                  title="Illustrative visual pellicle-development trend")
    fig.update_yaxes(range=[0, 5])
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### Process flow – click through the project stages")
    stages = [
        ("1. Collect and sort", "Collect temple flower waste and discarded tender coconut water. Remove plastics, threads and visibly spoiled material."),
        ("2. Wash and extract", "Wash flowers, grind with clean water, and prepare an aqueous flower extract."),
        ("3. Filter", "Filter flower extract and coconut water separately through clean muslin cloth to remove suspended solids."),
        ("4. Mix and characterize", "Combine the liquid substrates at a documented experimental ratio. Measure and record pH and °Brix."),
        ("5. Prepare medium", "Prepare and sterilize the fermentation medium using the validated procedure in a supervised biotechnology laboratory."),
        ("6. Inoculate", "Inoculate aseptically with an authenticated cellulose-producing culture, such as Komagataeibacter xylinus, under institutional supervision."),
        ("7. Static fermentation", "Maintain the validated laboratory conditions. The supplied presentation describes approximately 30 °C, five days, no shaking, and oxygen access at the air–liquid interface."),
        ("8. Harvest and characterize", "If a pellicle forms, harvest and purify it using an approved lab protocol. Measure wet mass, dry mass and water-holding capacity.")
    ]
    for title, desc in stages:
        with st.expander(title, expanded=False):
            st.write(desc)
    st.warning("This is a process-visualization tool, not a microbial culture protocol. Do not grow unknown microorganisms at home. Culture handling, sterilization and purification belong in a supervised laboratory.")

with tab3:
    st.markdown("### Calculated performance indicators")
    volume_l = culture_volume_ml / 1000
    if dry_g > wet_g:
        st.error("Dry mass cannot exceed wet mass. Check the entered measurements.")
    elif volume_l <= 0:
        st.error("Culture volume must be greater than zero.")
    else:
        yield_gl = dry_g / volume_l
        whc = ((wet_g - dry_g) / dry_g * 100) if dry_g > 0 else None
        a, b = st.columns(2)
        a.metric("Cellulose yield", f"{yield_gl:.2f} g/L")
        b.metric("Water-holding capacity", f"{whc:.1f}%" if whc is not None else "Not calculable")
        st.latex(r"\\text{Yield (g/L)}=\\frac{\\text{Dry cellulose mass (g)}}{\\text{Culture volume (L)}}")
        st.latex(r"\\text{WHC (\\%)}=\\frac{W_w-W_d}{W_d}\\times100")
        st.write("Where Ww = wet mass and Wd = dry mass.")
        result = pd.DataFrame([{
            "Culture volume (mL)": culture_volume_ml, "Wet mass (g)": wet_g,
            "Dry mass (g)": dry_g, "Yield (g/L)": round(yield_gl, 3),
            "WHC (%)": round(whc, 2) if whc is not None else None
        }])
        st.download_button("Download calculated results (CSV)", result.to_csv(index=False), "cellulose_results.csv", "text/csv")
        st.caption("These calculations use the values entered in the sidebar. They do not validate whether the sample is bacterial cellulose.")

with tab4:
    st.markdown("### Interpretation of the entered data")
    st.write(f"- The coconut-water sample has a pH {abs(flower_ph-coconut_ph):.1f} units {'lower' if coconut_ph < flower_ph else 'higher'} than the flower extract.")
    st.write(f"- The coconut-water sample has {abs(coconut_brix-flower_brix):.1f} °Brix {'more' if coconut_brix > flower_brix else 'less'} soluble solids than the flower extract.")
    if dry_g > 0 and culture_volume_ml > 0 and wet_g >= dry_g:
        st.write(f"- From the entered masses, calculated yield is **{dry_g/(culture_volume_ml/1000):.2f} g/L**.")
        st.write(f"- From the entered wet and dry masses, calculated water-holding capacity is **{(wet_g-dry_g)/dry_g*100:.1f}%**.")
    st.markdown("#### Data-quality note")
    st.warning("The supplied PPT contains a results table on page 13 listing 18.5 g wet mass, 1.25 g dry mass, 100 mL culture volume, 12.5 g/L yield and 1,380% WHC. However, its conclusion on page 14 says actual yield and WHC measurements are unavailable. The listed masses mathematically give 12.5 g/L yield and 1,380% WHC, but confirm the original lab notebook before presenting them as verified results.")
    st.markdown("#### Suggested conclusion")
    st.write("The dashboard organizes substrate characterization, five-day visual observations and cellulose performance calculations. Experimental conclusions should be based on authenticated culture work, documented methods and measured laboratory data. A visible pellicle alone does not prove its chemical identity as cellulose.")
    st.download_button("Download substrate and observation data (CSV)",
                       sub.to_csv(index=False), "substrate_data.csv", "text/csv")

st.divider()
st.caption("Capstone demonstration software • Values are editable • Illustrative observations must not be reported as measured experimental data.")
