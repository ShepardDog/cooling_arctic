import streamlit as st
import math
import textwrap

#co2 = 445
#Card variables 
ice = temp = ch4= co2 = 0
co2_p = ice_p = temp_p = ch4_p = 0

#Annual methane and Co2 release global values current trends
#CH4 release from animal ag
ch4_aa = 142
#CH4 release from land fill
ch4_lf = 68
#CH4 release from paddy
ch4_pad = 60
#CO2 release from fossile fuel




# Calculates total carbon removed by tundra and kelp, given period (years) and area (ha)
def tundra_kelp_emission(period, area):
    if area <= 0 or period <= 0:
        return 0

    if period <= 5:
        return area * 0.4 * period * -1
    else:
        base = area * 0.4 * 5 * -1
        decay_years = period - 5
        decay_total = sum(calculate_yearly_rate(decay_years, area))
        return base + decay_total

# Returns a list of sequestration values (already multiplied by area, negative for removal)
def calculate_yearly_rate(years, area):
    k = 0.07  # Use 0.07 for realistic decay
    rates = []
    for i in range(1, years + 1):
        rate = 0.4 * math.exp(-k * i)
        rates.append(rate * area * -1)
    return rates


def peatland_restoration(period, area):
    if area <= 0 or period <= 0:
        return 0
    
    total_benefit = 0
    
    for year in range(1, period + 1):
        if year <= 10:
            # Increasing benefits years 1-10
            annual_rate = 10 + (year * 1)  # 10 to 20 t/ha/year
        else:
            # Declining benefits years 11-20
            decline_years = year - 10
            annual_rate = 20 - (decline_years * 0.8)  # 20 down to ~12
        
        total_benefit += area * annual_rate * -1  # negative = CO2 benefit
    
    return total_benefit


def calculate_aa_release(years, area):
     if years == 0 and area == 0:
         return 0

     elif years >0 and area <= 0:
         #Assumed that based on current trends the amount of CH4 released into atmosphere
         return years * ch4_aa

def calculate_lf_release(years, area): 
    if years == 0 and area == 0:
         return 0

    elif years >0 and area <= 0:
         #Assumed that based on current trends the amount of CH4 released into atmosphere
         return years * ch4_lf
        
# Reduce padding from Streamlit's main container
st.markdown("""
    <style>
    .block-container {
        padding-top: 1rem !important; /* Default is about 6rem */
    }
    /* Collapse Streamlit container spacing */
div[data-testid="stMarkdownContainer"] { margin-bottom: 0 !important; padding-bottom: 0 !important; }
div[data-testid="stSlider"] { margin-top: 0 !important; padding-top: 0 !important; }

/* label bits */
.slider_title{
  color:#708090;
  font-weight:500;        /* fix */
  font-size:1.0em;
  line-height:1.1;        
  display:inline-inline;   /* so margin works if needed */
  margin:0;  
  padding-bottom:0;            /* single source of truth */
}
.slider_emoji{
  font-size:1.5em;
  line-height:1; 
  display:inline-inline;   /* keep on same line */
  vertical-align:middle;
  margin-left:6px;        /* small space after title */
  margin:0;               /* no extra bottom margin */
  padding-bottom: 0 !important;
}
.card{
    background-color: #BFD7ED; 
    padding: 20px; 
    border-radius: 10px; 
    text-align: center;"
    }

.card_heading{
    margin-bottom: 2px;

}    
.variable {
    font-size: large; 
    font-weight: bold; 
    margin-top: 10px;
}   
.description{
    font-size: 0.5em; 
    color: purple;
    margin-top: 0;
    padding-top:0;

} 

         
   
</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    "<h1 style='color: SteelBlue; text-align: center;'>How Peat, Kelp, and 20 Years Can Buy Us Time: A Carbon Model for the Arctic</h1>",
    unsafe_allow_html=True
)

# Subtitle
st.markdown(
    """
    <p style='color: Navy; text-align: center; font-size: 20px;'>
    Explore how climate interventions can slow Arctic warming, extend summer sea ice,
    and improve survival of Arctic species.
    </p>
    """,
    unsafe_allow_html=True
)

tundra = peat = kelp = paddy = ice = curlty = cloud = land_fill  = t = fossil = 0
st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Time (years). </span>'
                '<span class="slider_emoji">🕰️</span>'
                '</div>',unsafe_allow_html=True)
t = st.slider("", min_value=0, max_value=20, step=1, key="time")
st.markdown("<div style='height:8px'></div>",unsafe_allow_html=True)

col1,space, col2,col3,space,col4 = st.columns([2, 0.25,2,2, 0.25,2])

to_do = ["Tundra", "Kelp Cultivation", "Peatland restoration", "Sea Ice Cover", "Cloud Brightening"]

metrics = ["co2", "ch4", "temprature", "summer"]

metrics_p = ["co2_p", "ch4_p", "temprature_p", "summer_p"]


peat_rest =0

 
with col1:
        
        for i in range(len(to_do)):
           
            if to_do[i] == "Tundra":
                st.markdown('<div style="margin-bottom:-4px;">' 
                '<span class="slider_title">Tundra Restoration (ha). </span>'
                '<span class="slider_emoji">🌱</span>'
                '</div>',unsafe_allow_html=True)
                st.markdown("<div style='margin-top: -15px;'></div>", unsafe_allow_html=True)
                tundra = st.slider("", min_value=0, max_value=500000, step=100, key=f"slider_{i}")
                st.markdown("<div style='height:6px'></div>",unsafe_allow_html=True)

            elif to_do[i] == "Kelp Cultivation":
                st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Kelp Cultivation (ha)</span>'
                '<span class="slider_emoji">🌊</span>'
                '</div>',unsafe_allow_html=True)
                kelp = st.slider("", min_value=0, max_value=200000, step=40, key=f"slider_{i}")
                 
            elif to_do[i] == "Sea Ice Cover":
                st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Sea Ice Cover (Km²). </span>'
                '<span class="slider_emoji">❄️</span>'
                '</div>',unsafe_allow_html=True)
                sea_ice = st.slider("", min_value=0, max_value=4500000, step=850, key=f"slider_{i}")

            elif to_do[i] == "Cloud Brightening":
                st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Cloud Brightening </span>'
                '<span class="slider_emoji">🌨️</span>'
                '</div>',unsafe_allow_html=True)
                cloud = st.slider("", min_value=0, max_value=100, step=1, key=f"slider_{i}")
                 
            elif to_do[i] == "Peatland restoration":
                st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Peatland restoration (ha) </span>'
                '<span class="slider_emoji">🌾</span>'
                '</div>',unsafe_allow_html=True)
                peat = st.slider("", min_value=0, max_value=800000, step=150, key=f"slider_{i}")
        

emmitters = ["animal_ag", "fossil_fuel", "land_fill","paddy" ]
with col4:
    
    for n in range (len(emmitters)):
        if emmitters[n]== "animal_ag":
                st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Animal Agriculture (ha). </span>'
                '<span class="slider_emoji">🐄</span>'
                '</div>',unsafe_allow_html=True)
                animal_ag = st.slider("", min_value=0, max_value=500000, step=100, key=f"slider_{i+n+1}")

        elif emmitters[n] == "fossil_fuel":
            st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Fossil Fuel </span>'
                '<span class="slider_emoji">⛽</span>'
                '</div>' ,unsafe_allow_html=True)
            fossil = st.slider("", min_value=0, max_value=100, step=1, key=f"slider_{i+n+1}")

        elif emmitters[n] == "land_fill":
            st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Land Fill (ha) </span>'
                '<span class="slider_emoji">🚮</span>'
                '</div>' ,unsafe_allow_html=True)
            land = st.slider("", min_value=0, max_value=100, step=1, key=f"slider_{i+n+1}")
        elif emmitters[n] == "paddy":
            st.markdown('<div style="margin-bottom:-6px;">' 
                '<span class="slider_title">Rice Paddy cultivation (ha) </span>'
                '<span class="slider_emoji">🍚</span>'
                '</div>' ,unsafe_allow_html=True)
            paddy = st.slider("", min_value=0, max_value=100, step=1, key=f"slider_{i+n+1}")              

tundra_rest = tundra_kelp_emission(t, tundra)

kelp_cult = tundra_kelp_emission(t, kelp)
peat_rest = peatland_restoration(t, peat)
crulty = calculate_aa_release(t, animal_ag)
land_fill = calculate_lf_release(t, land)

co2 = ( tundra_rest + kelp_cult  + ice + curlty + cloud + land_fill +peat_rest  ) 
co2 = round(co2/1000000, 3)
ch4 = crulty+peat_rest+land_fill





with col2:
        for j in range(len(metrics)):
            if metrics[j] == "co2":
                st.markdown(textwrap.dedent(f"""
<div class="card">
    <div style="text-align: center; line-height: 1.1;">
        <span style="font-size: 2.5em; font-weight: bold; color: #1e3a8a;">{co2}</span><br>
        <span style="font-size: 1em; font-weight: 400; color: #64748b;">Mt CO₂</span>
    </div>
    <div class="description">Were Added</div>
    <div><h3 class="variable"></h3></div>
</div>
"""), unsafe_allow_html=True)

               
                   
            elif metrics[j] == "ch4":
                st.markdown(textwrap.dedent(f"""
<div class="card">
    <div style="text-align: center; line-height: 1.1;">
        <span style="font-size: 2.5em; font-weight: bold; color: #1e3a8a;">{ch4}</span><br>
        <span style="font-size: 1em; font-weight: 400; color: #64748b;">Mt CH₄</span>
    </div>
    <div class="description">methane will enter the atmosphere — in spite of your intervention — animal agriculture, landfills, and rice paddies</div>
    
</div>
"""), unsafe_allow_html=True)
               
            elif metrics[j] == "temprature":
              st.markdown(f"""<div class="card"><h3 class="card_heading">Increase in Temprature</h3>
              <div><h3 class=variable>{temp}</h3> </div></div>             
    """, unsafe_allow_html=True)
            elif metrics[j] == "summer":
              st.markdown(f"""<div class="card"><h3 class="card_heading">Increase in Summer Sea Ice</h3>
              <div><h3 class=variable>{ice}</h3> </div></div>             
    """, unsafe_allow_html=True)
       
emmitters = ["animal_ag", "fossil_fuel", "paddy", "land_fill"]  


    
    
with col3:
    for k in range (len(metrics_p)):
        if metrics_p[k] ==  "co2_p":
            st.markdown(f"""<div class="card"><h3 class="card_heading">MtCO₂</h3>
               <div class="description">Share of future CO₂ growth offset</div>
               <div><h3 class=variable>{co2_p}</h3> </div></div>             
    """, unsafe_allow_html=True)
               #st.write("Your Reduction Impact: tCO")
               
                   
        elif metrics_p[k] == "ch4_p":
            st.markdown(f"""<div class="card" background-color="#E6E6FA"><h3 class="card_heading">mt Methene</h3>
               <div class="description">Share of future Methene growth offset</div>
               <div><h3 class=variable>{ch4_p}</h3> </div></div>             
    """, unsafe_allow_html=True)
               
        elif metrics_p[k] == "temprature_p":
              st.markdown(f"""<div class="card"><h3 class="card_heading">Off set in Temprature rise</h3>
              <div><h3 class=variable>{temp_p}</h3> </div></div>             
    """, unsafe_allow_html=True)
        elif metrics_p[k] == "summer_p":
              st.markdown(f"""<div class="card"><h3 class="card_heading">Increase in Summer Sea Ice</h3>
              <div><h3 class=variable>{ice_p}</h3> </div></div>             
    """, unsafe_allow_html=True)
             
                 

        


      