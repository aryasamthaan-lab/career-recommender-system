import streamlit as st
import pandas as pd
import json
import random

# Set page config
st.set_page_config(page_title="Career Recommender System", layout="wide")

# Embedded Taxonomy Data (250+ interests per stream with specific skills)
taxonomy = {
    "Science": {
        "interests": [
            "Agriculture",
            "Agriculture Development",
            "Agriculture Education",
            "Agriculture Quality Control",
            "Agriculture Research",
            "Agriculture Safety",
            "Agriculture Strategy",
            "Agriculture Systems",
            "Architecture",
            "Architecture Analysis",
            "Architecture Design",
            "Architecture Management",
            "Architecture Planning",
            "Architecture Quality Control",
            "Architecture Support",
            "Aviation",
            "Aviation Administration",
            "Aviation Consultancy",
            "Aviation Design",
            "Aviation Development",
            "Aviation Management",
            "Aviation Research",
            "Biology",
            "Biology Analysis",
            "Biology Development",
            "Biology Education",
            "Biology Management",
            "Biology Planning",
            "Biology Sales",
            "Biology Strategy",
            "Biology Systems",
            "Biotech",
            "Biotech Design",
            "Biotech Development",
            "Biotech Innovation",
            "Biotech Management",
            "Biotech Operations",
            "Biotech Planning",
            "Biotech Quality Control",
            "Biotech Research",
            "Biotech Support",
            "Biotech Systems",
            "Chemistry",
            "Chemistry Education",
            "Chemistry Planning",
            "Chemistry Quality Control",
            "Chemistry Sales",
            "Chemistry Support",
            "Chemistry Technology",
            "Data",
            "Data Administration",
            "Data Consultancy",
            "Data Education",
            "Data Innovation",
            "Data Research",
            "Data Strategy",
            "Data Systems",
            "Data Technology",
            "Defense",
            "Defense Analysis",
            "Defense Consultancy",
            "Defense Design",
            "Defense Ethics",
            "Defense Planning",
            "Defense Policy",
            "Defense Quality Control",
            "Defense Research",
            "Energy",
            "Energy Analysis",
            "Energy Consultancy",
            "Energy Development",
            "Energy Operations",
            "Energy Quality Control",
            "Energy Support",
            "Energy Systems",
            "Energy Technology",
            "Engineering",
            "Engineering Analysis",
            "Engineering Design",
            "Engineering Ethics",
            "Engineering Innovation",
            "Engineering Management",
            "Engineering Operations",
            "Engineering Research",
            "Engineering Strategy",
            "Engineering Support",
            "Engineering Systems",
            "Engineering Technology",
            "Environment",
            "Environment Analysis",
            "Environment Development",
            "Environment Operations",
            "Environment Planning",
            "Environment Quality Control",
            "Environment Research",
            "Environment Strategy",
            "Environment Support",
            "Environment Technology",
            "Forensics",
            "Forensics Administration",
            "Forensics Development",
            "Forensics Ethics",
            "Forensics Operations",
            "Forensics Planning",
            "Forensics Policy",
            "Forensics Quality Control",
            "Forensics Research",
            "Forensics Support",
            "Genetics",
            "Genetics Education",
            "Genetics Innovation",
            "Genetics Policy",
            "Genetics Research",
            "Genetics Strategy",
            "Genetics Support",
            "Genetics Systems",
            "Geology",
            "Geology Administration",
            "Geology Consultancy",
            "Geology Design",
            "Geology Ethics",
            "Geology Quality Control",
            "Geology Strategy",
            "Geology Systems",
            "Geology Technology",
            "Healthcare",
            "Healthcare Analysis",
            "Healthcare Design",
            "Healthcare Development",
            "Healthcare Education",
            "Healthcare Management",
            "Healthcare Planning",
            "Healthcare Policy",
            "Healthcare Quality Control",
            "Healthcare Research",
            "Healthcare Support",
            "Healthcare Systems",
            "Manufacturing",
            "Manufacturing Administration",
            "Manufacturing Consultancy",
            "Manufacturing Education",
            "Manufacturing Ethics",
            "Manufacturing Innovation",
            "Manufacturing Management",
            "Manufacturing Operations",
            "Manufacturing Policy",
            "Manufacturing Safety",
            "Manufacturing Support",
            "Marine",
            "Marine Analysis",
            "Marine Consultancy",
            "Marine Ethics",
            "Marine Operations",
            "Marine Policy",
            "Marine Quality Control",
            "Marine Sales",
            "Marine Support",
            "Mathematics",
            "Mathematics Administration",
            "Mathematics Development",
            "Mathematics Education",
            "Mathematics Management",
            "Mathematics Quality Control",
            "Mathematics Sales",
            "Mathematics Support",
            "Mathematics Technology",
            "Medical",
            "Medical Design",
            "Medical Education",
            "Medical Planning",
            "Medical Research",
            "Medical Safety",
            "Medical Sales",
            "Meteorology",
            "Meteorology Administration",
            "Meteorology Analysis",
            "Meteorology Development",
            "Meteorology Education",
            "Meteorology Ethics",
            "Meteorology Innovation",
            "Meteorology Management",
            "Meteorology Quality Control",
            "Meteorology Safety",
            "Meteorology Systems",
            "Meteorology Technology",
            "Neuroscience",
            "Neuroscience Development",
            "Neuroscience Operations",
            "Neuroscience Research",
            "Neuroscience Safety",
            "Neuroscience Technology",
            "Pharmacy",
            "Pharmacy Administration",
            "Pharmacy Design",
            "Pharmacy Development",
            "Pharmacy Education",
            "Pharmacy Operations",
            "Pharmacy Quality Control",
            "Pharmacy Safety",
            "Pharmacy Sales",
            "Pharmacy Systems",
            "Physics",
            "Physics Analysis",
            "Physics Design",
            "Physics Development",
            "Physics Innovation",
            "Physics Quality Control",
            "Physics Sales",
            "Physics Support",
            "Physics Systems",
            "Research",
            "Research Consultancy",
            "Research Development",
            "Research Management",
            "Research Planning",
            "Research Quality Control",
            "Research Support",
            "Research Technology",
            "Robotics",
            "Robotics Administration",
            "Robotics Analysis",
            "Robotics Design",
            "Robotics Ethics",
            "Robotics Innovation",
            "Robotics Operations",
            "Robotics Policy",
            "Robotics Quality Control",
            "Robotics Safety",
            "Robotics Sales",
            "Space",
            "Space Analysis",
            "Space Consultancy",
            "Space Education",
            "Space Management",
            "Space Planning",
            "Space Policy",
            "Space Research",
            "Space Safety",
            "Space Sales",
            "Space Technology",
            "Technology",
            "Technology Consultancy",
            "Technology Design",
            "Technology Development",
            "Technology Innovation",
            "Technology Operations",
            "Technology Planning",
            "Technology Policy",
            "Technology Support",
            "Technology Technology",
            "Telecommunications",
            "Telecommunications Administration",
            "Telecommunications Ethics",
            "Telecommunications Innovation",
            "Telecommunications Management",
            "Telecommunications Operations",
            "Telecommunications Research",
            "Telecommunications Safety",
            "Telecommunications Sales",
            "Telecommunications Support"
        ],
        "interest_skills": {
            "Engineering": [
                "Data Analysis",
                "Technical Writing",
                "Problem Solving",
                "Risk Assessment"
            ],
            "Medical": [
                "Research",
                "Problem Solving",
                "Market Analysis",
                "Lab Techniques"
            ],
            "Research": [
                "Software Proficiency",
                "Data Analysis",
                "Lab Techniques",
                "Technical Writing"
            ],
            "Technology": [
                "Technical Writing",
                "Research",
                "Data Analysis",
                "Risk Assessment"
            ],
            "Environment": [
                "Risk Assessment",
                "Financial Literacy",
                "Lab Techniques",
                "Strategic Planning"
            ],
            "Space": [
                "Market Analysis",
                "Risk Assessment",
                "Problem Solving",
                "Financial Literacy"
            ],
            "Agriculture": [
                "Problem Solving",
                "Coding",
                "Mathematics",
                "Lab Techniques"
            ],
            "Data": [
                "Risk Assessment",
                "Research",
                "Software Proficiency",
                "Financial Literacy"
            ],
            "Physics": [
                "Strategic Planning",
                "Market Analysis",
                "Software Proficiency",
                "Technical Writing"
            ],
            "Chemistry": [
                "Financial Literacy",
                "Software Proficiency",
                "Technical Writing",
                "Coding"
            ],
            "Biology": [
                "Mathematics",
                "Market Analysis",
                "Research",
                "Technical Writing"
            ],
            "Mathematics": [
                "Strategic Planning",
                "Lab Techniques",
                "Mathematics",
                "Data Analysis"
            ],
            "Forensics": [
                "Strategic Planning",
                "Lab Techniques",
                "Research",
                "Mathematics"
            ],
            "Robotics": [
                "Strategic Planning",
                "Lab Techniques",
                "Coding",
                "Market Analysis"
            ],
            "Energy": [
                "Research",
                "Software Proficiency",
                "Mathematics",
                "Technical Writing"
            ],
            "Healthcare": [
                "Mathematics",
                "Coding",
                "Lab Techniques",
                "Strategic Planning"
            ],
            "Marine": [
                "Data Analysis",
                "Risk Assessment",
                "Software Proficiency",
                "Technical Writing"
            ],
            "Genetics": [
                "Data Analysis",
                "Market Analysis",
                "Coding",
                "Mathematics"
            ],
            "Neuroscience": [
                "Strategic Planning",
                "Financial Literacy",
                "Research",
                "Coding"
            ],
            "Pharmacy": [
                "Coding",
                "Mathematics",
                "Software Proficiency",
                "Risk Assessment"
            ],
            "Geology": [
                "Coding",
                "Risk Assessment",
                "Financial Literacy",
                "Data Analysis"
            ],
            "Meteorology": [
                "Financial Literacy",
                "Risk Assessment",
                "Market Analysis",
                "Technical Writing"
            ],
            "Architecture": [
                "Technical Writing",
                "Risk Assessment",
                "Problem Solving",
                "Lab Techniques"
            ],
            "Aviation": [
                "Mathematics",
                "Strategic Planning",
                "Financial Literacy",
                "Coding"
            ],
            "Defense": [
                "Mathematics",
                "Data Analysis",
                "Research",
                "Financial Literacy"
            ],
            "Manufacturing": [
                "Lab Techniques",
                "Strategic Planning",
                "Mathematics",
                "Problem Solving"
            ],
            "Telecommunications": [
                "Market Analysis",
                "Lab Techniques",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Biotech": [
                "Market Analysis",
                "Research",
                "Technical Writing",
                "Mathematics"
            ],
            "Architecture Management": [
                "Financial Literacy",
                "Coding",
                "Mathematics",
                "Software Proficiency"
            ],
            "Data Research": [
                "Lab Techniques",
                "Market Analysis",
                "Risk Assessment",
                "Mathematics"
            ],
            "Neuroscience Technology": [
                "Strategic Planning",
                "Lab Techniques",
                "Software Proficiency",
                "Technical Writing"
            ],
            "Space Safety": [
                "Software Proficiency",
                "Lab Techniques",
                "Financial Literacy",
                "Data Analysis"
            ],
            "Space Education": [
                "Financial Literacy",
                "Risk Assessment",
                "Strategic Planning",
                "Research"
            ],
            "Physics Design": [
                "Market Analysis",
                "Coding",
                "Financial Literacy",
                "Software Proficiency"
            ],
            "Research Management": [
                "Lab Techniques",
                "Risk Assessment",
                "Market Analysis",
                "Software Proficiency"
            ],
            "Biotech Research": [
                "Research",
                "Software Proficiency",
                "Risk Assessment",
                "Data Analysis"
            ],
            "Genetics Education": [
                "Technical Writing",
                "Coding",
                "Financial Literacy",
                "Research"
            ],
            "Robotics Ethics": [
                "Technical Writing",
                "Coding",
                "Data Analysis",
                "Strategic Planning"
            ],
            "Data Systems": [
                "Problem Solving",
                "Mathematics",
                "Research",
                "Market Analysis"
            ],
            "Genetics Strategy": [
                "Strategic Planning",
                "Technical Writing",
                "Coding",
                "Research"
            ],
            "Manufacturing Policy": [
                "Market Analysis",
                "Coding",
                "Problem Solving",
                "Software Proficiency"
            ],
            "Biotech Quality Control": [
                "Technical Writing",
                "Market Analysis",
                "Lab Techniques",
                "Problem Solving"
            ],
            "Telecommunications Innovation": [
                "Research",
                "Mathematics",
                "Market Analysis",
                "Lab Techniques"
            ],
            "Neuroscience Operations": [
                "Market Analysis",
                "Mathematics",
                "Data Analysis",
                "Coding"
            ],
            "Energy Development": [
                "Lab Techniques",
                "Research",
                "Technical Writing",
                "Data Analysis"
            ],
            "Meteorology Systems": [
                "Strategic Planning",
                "Lab Techniques",
                "Coding",
                "Software Proficiency"
            ],
            "Meteorology Innovation": [
                "Problem Solving",
                "Coding",
                "Technical Writing",
                "Strategic Planning"
            ],
            "Pharmacy Sales": [
                "Financial Literacy",
                "Problem Solving",
                "Data Analysis",
                "Risk Assessment"
            ],
            "Manufacturing Innovation": [
                "Financial Literacy",
                "Mathematics",
                "Coding",
                "Technical Writing"
            ],
            "Aviation Research": [
                "Problem Solving",
                "Mathematics",
                "Financial Literacy",
                "Technical Writing"
            ],
            "Healthcare Policy": [
                "Financial Literacy",
                "Risk Assessment",
                "Coding",
                "Lab Techniques"
            ],
            "Geology Administration": [
                "Research",
                "Software Proficiency",
                "Risk Assessment",
                "Technical Writing"
            ],
            "Biotech Design": [
                "Strategic Planning",
                "Lab Techniques",
                "Technical Writing",
                "Data Analysis"
            ],
            "Marine Sales": [
                "Coding",
                "Software Proficiency",
                "Financial Literacy",
                "Market Analysis"
            ],
            "Physics Innovation": [
                "Coding",
                "Strategic Planning",
                "Problem Solving",
                "Risk Assessment"
            ],
            "Chemistry Education": [
                "Market Analysis",
                "Technical Writing",
                "Financial Literacy",
                "Coding"
            ],
            "Energy Operations": [
                "Risk Assessment",
                "Technical Writing",
                "Financial Literacy",
                "Data Analysis"
            ],
            "Engineering Design": [
                "Data Analysis",
                "Market Analysis",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Manufacturing Management": [
                "Software Proficiency",
                "Mathematics",
                "Research",
                "Financial Literacy"
            ],
            "Engineering Operations": [
                "Data Analysis",
                "Technical Writing",
                "Software Proficiency",
                "Mathematics"
            ],
            "Meteorology Analysis": [
                "Mathematics",
                "Software Proficiency",
                "Coding",
                "Market Analysis"
            ],
            "Geology Systems": [
                "Mathematics",
                "Research",
                "Lab Techniques",
                "Software Proficiency"
            ],
            "Mathematics Development": [
                "Research",
                "Coding",
                "Risk Assessment",
                "Data Analysis"
            ],
            "Geology Quality Control": [
                "Market Analysis",
                "Coding",
                "Research",
                "Risk Assessment"
            ],
            "Engineering Technology": [
                "Market Analysis",
                "Lab Techniques",
                "Research",
                "Strategic Planning"
            ],
            "Environment Analysis": [
                "Financial Literacy",
                "Research",
                "Software Proficiency",
                "Risk Assessment"
            ],
            "Healthcare Research": [
                "Strategic Planning",
                "Risk Assessment",
                "Technical Writing",
                "Coding"
            ],
            "Space Consultancy": [
                "Strategic Planning",
                "Coding",
                "Technical Writing",
                "Software Proficiency"
            ],
            "Biotech Development": [
                "Market Analysis",
                "Risk Assessment",
                "Coding",
                "Mathematics"
            ],
            "Aviation Development": [
                "Research",
                "Software Proficiency",
                "Strategic Planning",
                "Problem Solving"
            ],
            "Space Management": [
                "Financial Literacy",
                "Technical Writing",
                "Software Proficiency",
                "Lab Techniques"
            ],
            "Research Planning": [
                "Data Analysis",
                "Technical Writing",
                "Financial Literacy",
                "Lab Techniques"
            ],
            "Defense Planning": [
                "Technical Writing",
                "Risk Assessment",
                "Software Proficiency",
                "Research"
            ],
            "Healthcare Quality Control": [
                "Software Proficiency",
                "Risk Assessment",
                "Data Analysis",
                "Problem Solving"
            ],
            "Pharmacy Administration": [
                "Coding",
                "Mathematics",
                "Financial Literacy",
                "Risk Assessment"
            ],
            "Pharmacy Safety": [
                "Market Analysis",
                "Problem Solving",
                "Software Proficiency",
                "Risk Assessment"
            ],
            "Agriculture Safety": [
                "Problem Solving",
                "Risk Assessment",
                "Financial Literacy",
                "Market Analysis"
            ],
            "Defense Quality Control": [
                "Data Analysis",
                "Problem Solving",
                "Mathematics",
                "Software Proficiency"
            ],
            "Healthcare Design": [
                "Data Analysis",
                "Mathematics",
                "Research",
                "Lab Techniques"
            ],
            "Telecommunications Ethics": [
                "Risk Assessment",
                "Coding",
                "Software Proficiency",
                "Strategic Planning"
            ],
            "Physics Development": [
                "Data Analysis",
                "Risk Assessment",
                "Market Analysis",
                "Lab Techniques"
            ],
            "Robotics Sales": [
                "Risk Assessment",
                "Strategic Planning",
                "Software Proficiency",
                "Data Analysis"
            ],
            "Forensics Quality Control": [
                "Risk Assessment",
                "Data Analysis",
                "Financial Literacy",
                "Software Proficiency"
            ],
            "Healthcare Development": [
                "Software Proficiency",
                "Market Analysis",
                "Technical Writing",
                "Financial Literacy"
            ],
            "Defense Analysis": [
                "Market Analysis",
                "Lab Techniques",
                "Data Analysis",
                "Problem Solving"
            ],
            "Robotics Quality Control": [
                "Strategic Planning",
                "Mathematics",
                "Financial Literacy",
                "Risk Assessment"
            ],
            "Mathematics Technology": [
                "Market Analysis",
                "Problem Solving",
                "Risk Assessment",
                "Technical Writing"
            ],
            "Meteorology Safety": [
                "Data Analysis",
                "Risk Assessment",
                "Technical Writing",
                "Research"
            ],
            "Marine Policy": [
                "Mathematics",
                "Coding",
                "Research",
                "Financial Literacy"
            ],
            "Research Quality Control": [
                "Lab Techniques",
                "Mathematics",
                "Strategic Planning",
                "Software Proficiency"
            ],
            "Forensics Support": [
                "Research",
                "Financial Literacy",
                "Technical Writing",
                "Mathematics"
            ],
            "Engineering Systems": [
                "Risk Assessment",
                "Market Analysis",
                "Problem Solving",
                "Mathematics"
            ],
            "Data Strategy": [
                "Problem Solving",
                "Lab Techniques",
                "Mathematics",
                "Risk Assessment"
            ],
            "Healthcare Systems": [
                "Research",
                "Software Proficiency",
                "Market Analysis",
                "Risk Assessment"
            ],
            "Marine Analysis": [
                "Mathematics",
                "Technical Writing",
                "Financial Literacy",
                "Coding"
            ],
            "Environment Planning": [
                "Financial Literacy",
                "Risk Assessment",
                "Strategic Planning",
                "Research"
            ],
            "Environment Operations": [
                "Software Proficiency",
                "Coding",
                "Strategic Planning",
                "Mathematics"
            ],
            "Telecommunications Support": [
                "Research",
                "Risk Assessment",
                "Problem Solving",
                "Strategic Planning"
            ],
            "Pharmacy Quality Control": [
                "Mathematics",
                "Software Proficiency",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Space Policy": [
                "Technical Writing",
                "Problem Solving",
                "Research",
                "Strategic Planning"
            ],
            "Medical Sales": [
                "Risk Assessment",
                "Mathematics",
                "Coding",
                "Market Analysis"
            ],
            "Meteorology Development": [
                "Lab Techniques",
                "Data Analysis",
                "Market Analysis",
                "Research"
            ],
            "Technology Innovation": [
                "Software Proficiency",
                "Strategic Planning",
                "Data Analysis",
                "Lab Techniques"
            ],
            "Robotics Operations": [
                "Mathematics",
                "Data Analysis",
                "Problem Solving",
                "Technical Writing"
            ],
            "Neuroscience Research": [
                "Technical Writing",
                "Software Proficiency",
                "Lab Techniques",
                "Financial Literacy"
            ],
            "Agriculture Strategy": [
                "Coding",
                "Financial Literacy",
                "Strategic Planning",
                "Mathematics"
            ],
            "Biotech Operations": [
                "Strategic Planning",
                "Technical Writing",
                "Financial Literacy",
                "Lab Techniques"
            ],
            "Meteorology Administration": [
                "Research",
                "Market Analysis",
                "Technical Writing",
                "Lab Techniques"
            ],
            "Genetics Innovation": [
                "Strategic Planning",
                "Research",
                "Software Proficiency",
                "Financial Literacy"
            ],
            "Chemistry Support": [
                "Data Analysis",
                "Strategic Planning",
                "Financial Literacy",
                "Lab Techniques"
            ],
            "Meteorology Management": [
                "Mathematics",
                "Coding",
                "Problem Solving",
                "Market Analysis"
            ],
            "Chemistry Quality Control": [
                "Lab Techniques",
                "Mathematics",
                "Research",
                "Software Proficiency"
            ],
            "Energy Systems": [
                "Data Analysis",
                "Technical Writing",
                "Research",
                "Mathematics"
            ],
            "Biology Strategy": [
                "Coding",
                "Problem Solving",
                "Data Analysis",
                "Strategic Planning"
            ],
            "Pharmacy Design": [
                "Technical Writing",
                "Market Analysis",
                "Software Proficiency",
                "Coding"
            ],
            "Technology Operations": [
                "Lab Techniques",
                "Risk Assessment",
                "Strategic Planning",
                "Coding"
            ],
            "Geology Technology": [
                "Risk Assessment",
                "Strategic Planning",
                "Lab Techniques",
                "Problem Solving"
            ],
            "Data Technology": [
                "Strategic Planning",
                "Lab Techniques",
                "Technical Writing",
                "Data Analysis"
            ],
            "Data Consultancy": [
                "Problem Solving",
                "Data Analysis",
                "Research",
                "Technical Writing"
            ],
            "Engineering Analysis": [
                "Mathematics",
                "Lab Techniques",
                "Research",
                "Data Analysis"
            ],
            "Manufacturing Ethics": [
                "Strategic Planning",
                "Research",
                "Software Proficiency",
                "Lab Techniques"
            ],
            "Energy Quality Control": [
                "Financial Literacy",
                "Software Proficiency",
                "Strategic Planning",
                "Data Analysis"
            ],
            "Environment Quality Control": [
                "Risk Assessment",
                "Problem Solving",
                "Data Analysis",
                "Mathematics"
            ],
            "Forensics Administration": [
                "Software Proficiency",
                "Technical Writing",
                "Mathematics",
                "Research"
            ],
            "Space Planning": [
                "Problem Solving",
                "Risk Assessment",
                "Market Analysis",
                "Coding"
            ],
            "Engineering Management": [
                "Research",
                "Financial Literacy",
                "Mathematics",
                "Strategic Planning"
            ],
            "Agriculture Research": [
                "Lab Techniques",
                "Risk Assessment",
                "Strategic Planning",
                "Financial Literacy"
            ],
            "Architecture Analysis": [
                "Market Analysis",
                "Strategic Planning",
                "Mathematics",
                "Coding"
            ],
            "Research Technology": [
                "Technical Writing",
                "Problem Solving",
                "Market Analysis",
                "Coding"
            ],
            "Aviation Consultancy": [
                "Lab Techniques",
                "Mathematics",
                "Strategic Planning",
                "Research"
            ],
            "Meteorology Ethics": [
                "Lab Techniques",
                "Problem Solving",
                "Risk Assessment",
                "Software Proficiency"
            ],
            "Healthcare Management": [
                "Lab Techniques",
                "Risk Assessment",
                "Data Analysis",
                "Mathematics"
            ],
            "Environment Development": [
                "Problem Solving",
                "Financial Literacy",
                "Software Proficiency",
                "Strategic Planning"
            ],
            "Healthcare Education": [
                "Technical Writing",
                "Market Analysis",
                "Risk Assessment",
                "Problem Solving"
            ],
            "Geology Ethics": [
                "Market Analysis",
                "Problem Solving",
                "Mathematics",
                "Software Proficiency"
            ],
            "Aviation Management": [
                "Software Proficiency",
                "Technical Writing",
                "Strategic Planning",
                "Risk Assessment"
            ],
            "Biotech Planning": [
                "Mathematics",
                "Problem Solving",
                "Market Analysis",
                "Technical Writing"
            ],
            "Environment Support": [
                "Problem Solving",
                "Strategic Planning",
                "Mathematics",
                "Financial Literacy"
            ],
            "Biology Sales": [
                "Data Analysis",
                "Software Proficiency",
                "Problem Solving",
                "Mathematics"
            ],
            "Agriculture Quality Control": [
                "Strategic Planning",
                "Research",
                "Data Analysis",
                "Risk Assessment"
            ],
            "Energy Consultancy": [
                "Research",
                "Financial Literacy",
                "Data Analysis",
                "Mathematics"
            ],
            "Defense Consultancy": [
                "Market Analysis",
                "Research",
                "Risk Assessment",
                "Lab Techniques"
            ],
            "Telecommunications Research": [
                "Problem Solving",
                "Market Analysis",
                "Mathematics",
                "Data Analysis"
            ],
            "Physics Systems": [
                "Coding",
                "Technical Writing",
                "Lab Techniques",
                "Research"
            ],
            "Medical Planning": [
                "Technical Writing",
                "Coding",
                "Problem Solving",
                "Market Analysis"
            ],
            "Environment Technology": [
                "Financial Literacy",
                "Market Analysis",
                "Strategic Planning",
                "Risk Assessment"
            ],
            "Biology Development": [
                "Problem Solving",
                "Research",
                "Mathematics",
                "Risk Assessment"
            ],
            "Research Support": [
                "Data Analysis",
                "Coding",
                "Technical Writing",
                "Financial Literacy"
            ],
            "Data Education": [
                "Research",
                "Market Analysis",
                "Technical Writing",
                "Lab Techniques"
            ],
            "Meteorology Education": [
                "Data Analysis",
                "Strategic Planning",
                "Coding",
                "Research"
            ],
            "Engineering Strategy": [
                "Strategic Planning",
                "Research",
                "Problem Solving",
                "Risk Assessment"
            ],
            "Telecommunications Administration": [
                "Coding",
                "Problem Solving",
                "Mathematics",
                "Strategic Planning"
            ],
            "Mathematics Administration": [
                "Problem Solving",
                "Technical Writing",
                "Software Proficiency",
                "Market Analysis"
            ],
            "Technology Development": [
                "Software Proficiency",
                "Coding",
                "Research",
                "Lab Techniques"
            ],
            "Space Research": [
                "Technical Writing",
                "Strategic Planning",
                "Data Analysis",
                "Research"
            ],
            "Space Analysis": [
                "Strategic Planning",
                "Data Analysis",
                "Mathematics",
                "Market Analysis"
            ],
            "Data Administration": [
                "Research",
                "Lab Techniques",
                "Risk Assessment",
                "Technical Writing"
            ],
            "Physics Quality Control": [
                "Market Analysis",
                "Software Proficiency",
                "Risk Assessment",
                "Lab Techniques"
            ],
            "Biology Planning": [
                "Market Analysis",
                "Coding",
                "Problem Solving",
                "Mathematics"
            ],
            "Forensics Policy": [
                "Research",
                "Technical Writing",
                "Risk Assessment",
                "Lab Techniques"
            ],
            "Agriculture Education": [
                "Technical Writing",
                "Strategic Planning",
                "Lab Techniques",
                "Coding"
            ],
            "Agriculture Development": [
                "Mathematics",
                "Risk Assessment",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Genetics Systems": [
                "Problem Solving",
                "Strategic Planning",
                "Data Analysis",
                "Risk Assessment"
            ],
            "Architecture Quality Control": [
                "Market Analysis",
                "Financial Literacy",
                "Problem Solving",
                "Mathematics"
            ],
            "Manufacturing Safety": [
                "Problem Solving",
                "Risk Assessment",
                "Lab Techniques",
                "Mathematics"
            ],
            "Space Sales": [
                "Mathematics",
                "Market Analysis",
                "Financial Literacy",
                "Technical Writing"
            ],
            "Forensics Planning": [
                "Strategic Planning",
                "Data Analysis",
                "Market Analysis",
                "Coding"
            ],
            "Physics Sales": [
                "Problem Solving",
                "Research",
                "Lab Techniques",
                "Software Proficiency"
            ],
            "Marine Operations": [
                "Software Proficiency",
                "Risk Assessment",
                "Lab Techniques",
                "Technical Writing"
            ],
            "Healthcare Support": [
                "Problem Solving",
                "Financial Literacy",
                "Technical Writing",
                "Data Analysis"
            ],
            "Medical Safety": [
                "Lab Techniques",
                "Coding",
                "Risk Assessment",
                "Financial Literacy"
            ],
            "Architecture Support": [
                "Risk Assessment",
                "Problem Solving",
                "Market Analysis",
                "Technical Writing"
            ],
            "Aviation Design": [
                "Mathematics",
                "Coding",
                "Research",
                "Technical Writing"
            ],
            "Agriculture Systems": [
                "Technical Writing",
                "Lab Techniques",
                "Research",
                "Data Analysis"
            ],
            "Marine Consultancy": [
                "Market Analysis",
                "Strategic Planning",
                "Research",
                "Risk Assessment"
            ],
            "Biotech Management": [
                "Mathematics",
                "Data Analysis",
                "Lab Techniques",
                "Risk Assessment"
            ],
            "Forensics Research": [
                "Strategic Planning",
                "Mathematics",
                "Technical Writing",
                "Coding"
            ],
            "Forensics Operations": [
                "Risk Assessment",
                "Software Proficiency",
                "Financial Literacy",
                "Market Analysis"
            ],
            "Genetics Policy": [
                "Financial Literacy",
                "Risk Assessment",
                "Data Analysis",
                "Mathematics"
            ],
            "Telecommunications Safety": [
                "Problem Solving",
                "Mathematics",
                "Risk Assessment",
                "Technical Writing"
            ],
            "Research Development": [
                "Market Analysis",
                "Software Proficiency",
                "Mathematics",
                "Risk Assessment"
            ],
            "Chemistry Technology": [
                "Coding",
                "Market Analysis",
                "Software Proficiency",
                "Mathematics"
            ],
            "Manufacturing Operations": [
                "Problem Solving",
                "Mathematics",
                "Strategic Planning",
                "Technical Writing"
            ],
            "Forensics Ethics": [
                "Technical Writing",
                "Research",
                "Financial Literacy",
                "Lab Techniques"
            ],
            "Engineering Support": [
                "Coding",
                "Research",
                "Data Analysis",
                "Software Proficiency"
            ],
            "Biotech Systems": [
                "Risk Assessment",
                "Financial Literacy",
                "Mathematics",
                "Data Analysis"
            ],
            "Genetics Research": [
                "Software Proficiency",
                "Financial Literacy",
                "Risk Assessment",
                "Strategic Planning"
            ],
            "Chemistry Sales": [
                "Strategic Planning",
                "Problem Solving",
                "Mathematics",
                "Software Proficiency"
            ],
            "Genetics Support": [
                "Technical Writing",
                "Financial Literacy",
                "Risk Assessment",
                "Coding"
            ],
            "Defense Design": [
                "Problem Solving",
                "Technical Writing",
                "Research",
                "Data Analysis"
            ],
            "Environment Research": [
                "Risk Assessment",
                "Technical Writing",
                "Research",
                "Problem Solving"
            ],
            "Manufacturing Administration": [
                "Strategic Planning",
                "Research",
                "Financial Literacy",
                "Data Analysis"
            ],
            "Marine Quality Control": [
                "Problem Solving",
                "Mathematics",
                "Lab Techniques",
                "Software Proficiency"
            ],
            "Pharmacy Education": [
                "Data Analysis",
                "Lab Techniques",
                "Software Proficiency",
                "Financial Literacy"
            ],
            "Manufacturing Education": [
                "Risk Assessment",
                "Strategic Planning",
                "Market Analysis",
                "Coding"
            ],
            "Technology Consultancy": [
                "Financial Literacy",
                "Coding",
                "Strategic Planning",
                "Software Proficiency"
            ],
            "Robotics Innovation": [
                "Research",
                "Mathematics",
                "Data Analysis",
                "Market Analysis"
            ],
            "Robotics Safety": [
                "Coding",
                "Market Analysis",
                "Financial Literacy",
                "Risk Assessment"
            ],
            "Energy Technology": [
                "Market Analysis",
                "Coding",
                "Financial Literacy",
                "Mathematics"
            ],
            "Technology Technology": [
                "Mathematics",
                "Strategic Planning",
                "Technical Writing",
                "Coding"
            ],
            "Architecture Design": [
                "Lab Techniques",
                "Problem Solving",
                "Research",
                "Mathematics"
            ],
            "Forensics Development": [
                "Lab Techniques",
                "Strategic Planning",
                "Financial Literacy",
                "Mathematics"
            ],
            "Medical Education": [
                "Lab Techniques",
                "Coding",
                "Problem Solving",
                "Research"
            ],
            "Robotics Policy": [
                "Mathematics",
                "Problem Solving",
                "Lab Techniques",
                "Coding"
            ],
            "Environment Strategy": [
                "Problem Solving",
                "Mathematics",
                "Strategic Planning",
                "Lab Techniques"
            ],
            "Data Innovation": [
                "Data Analysis",
                "Research",
                "Problem Solving",
                "Technical Writing"
            ],
            "Medical Research": [
                "Lab Techniques",
                "Mathematics",
                "Technical Writing",
                "Software Proficiency"
            ],
            "Marine Ethics": [
                "Data Analysis",
                "Coding",
                "Problem Solving",
                "Research"
            ],
            "Engineering Ethics": [
                "Problem Solving",
                "Financial Literacy",
                "Technical Writing",
                "Research"
            ],
            "Technology Planning": [
                "Problem Solving",
                "Coding",
                "Financial Literacy",
                "Mathematics"
            ],
            "Biotech Support": [
                "Mathematics",
                "Software Proficiency",
                "Strategic Planning",
                "Risk Assessment"
            ],
            "Manufacturing Consultancy": [
                "Research",
                "Risk Assessment",
                "Data Analysis",
                "Strategic Planning"
            ],
            "Neuroscience Development": [
                "Coding",
                "Financial Literacy",
                "Market Analysis",
                "Risk Assessment"
            ],
            "Geology Consultancy": [
                "Mathematics",
                "Strategic Planning",
                "Lab Techniques",
                "Problem Solving"
            ],
            "Mathematics Quality Control": [
                "Coding",
                "Financial Literacy",
                "Problem Solving",
                "Technical Writing"
            ],
            "Defense Policy": [
                "Risk Assessment",
                "Software Proficiency",
                "Mathematics",
                "Problem Solving"
            ],
            "Telecommunications Management": [
                "Data Analysis",
                "Market Analysis",
                "Research",
                "Problem Solving"
            ],
            "Geology Strategy": [
                "Strategic Planning",
                "Software Proficiency",
                "Lab Techniques",
                "Market Analysis"
            ],
            "Biology Education": [
                "Financial Literacy",
                "Lab Techniques",
                "Risk Assessment",
                "Research"
            ],
            "Pharmacy Development": [
                "Mathematics",
                "Research",
                "Market Analysis",
                "Software Proficiency"
            ],
            "Mathematics Support": [
                "Data Analysis",
                "Lab Techniques",
                "Market Analysis",
                "Mathematics"
            ],
            "Technology Design": [
                "Market Analysis",
                "Research",
                "Lab Techniques",
                "Coding"
            ],
            "Architecture Planning": [
                "Strategic Planning",
                "Market Analysis",
                "Risk Assessment",
                "Software Proficiency"
            ],
            "Medical Design": [
                "Problem Solving",
                "Financial Literacy",
                "Strategic Planning",
                "Technical Writing"
            ],
            "Mathematics Sales": [
                "Software Proficiency",
                "Lab Techniques",
                "Risk Assessment",
                "Coding"
            ],
            "Biotech Innovation": [
                "Mathematics",
                "Risk Assessment",
                "Market Analysis",
                "Problem Solving"
            ],
            "Technology Support": [
                "Problem Solving",
                "Financial Literacy",
                "Risk Assessment",
                "Research"
            ],
            "Neuroscience Safety": [
                "Market Analysis",
                "Financial Literacy",
                "Problem Solving",
                "Coding"
            ],
            "Defense Research": [
                "Financial Literacy",
                "Market Analysis",
                "Coding",
                "Technical Writing"
            ],
            "Physics Analysis": [
                "Research",
                "Data Analysis",
                "Market Analysis",
                "Technical Writing"
            ],
            "Biology Management": [
                "Software Proficiency",
                "Technical Writing",
                "Lab Techniques",
                "Problem Solving"
            ],
            "Aviation Administration": [
                "Technical Writing",
                "Coding",
                "Data Analysis",
                "Financial Literacy"
            ],
            "Meteorology Quality Control": [
                "Coding",
                "Lab Techniques",
                "Data Analysis",
                "Technical Writing"
            ],
            "Robotics Analysis": [
                "Data Analysis",
                "Risk Assessment",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Robotics Design": [
                "Strategic Planning",
                "Mathematics",
                "Problem Solving",
                "Financial Literacy"
            ],
            "Technology Policy": [
                "Market Analysis",
                "Software Proficiency",
                "Financial Literacy",
                "Data Analysis"
            ],
            "Physics Support": [
                "Technical Writing",
                "Software Proficiency",
                "Lab Techniques",
                "Mathematics"
            ],
            "Engineering Innovation": [
                "Data Analysis",
                "Lab Techniques",
                "Research",
                "Software Proficiency"
            ],
            "Geology Design": [
                "Technical Writing",
                "Data Analysis",
                "Market Analysis",
                "Problem Solving"
            ],
            "Pharmacy Systems": [
                "Research",
                "Problem Solving",
                "Financial Literacy",
                "Software Proficiency"
            ],
            "Manufacturing Support": [
                "Financial Literacy",
                "Coding",
                "Mathematics",
                "Problem Solving"
            ],
            "Pharmacy Operations": [
                "Market Analysis",
                "Strategic Planning",
                "Problem Solving",
                "Technical Writing"
            ],
            "Energy Support": [
                "Market Analysis",
                "Coding",
                "Financial Literacy",
                "Software Proficiency"
            ],
            "Chemistry Planning": [
                "Software Proficiency",
                "Financial Literacy",
                "Data Analysis",
                "Technical Writing"
            ],
            "Marine Support": [
                "Software Proficiency",
                "Market Analysis",
                "Technical Writing",
                "Strategic Planning"
            ],
            "Meteorology Technology": [
                "Risk Assessment",
                "Data Analysis",
                "Software Proficiency",
                "Problem Solving"
            ],
            "Telecommunications Sales": [
                "Technical Writing",
                "Software Proficiency",
                "Coding",
                "Lab Techniques"
            ],
            "Engineering Research": [
                "Technical Writing",
                "Coding",
                "Risk Assessment",
                "Software Proficiency"
            ],
            "Robotics Administration": [
                "Risk Assessment",
                "Lab Techniques",
                "Problem Solving",
                "Mathematics"
            ],
            "Mathematics Education": [
                "Strategic Planning",
                "Coding",
                "Mathematics",
                "Data Analysis"
            ],
            "Mathematics Management": [
                "Lab Techniques",
                "Risk Assessment",
                "Technical Writing",
                "Strategic Planning"
            ],
            "Defense Ethics": [
                "Research",
                "Financial Literacy",
                "Technical Writing",
                "Risk Assessment"
            ],
            "Biology Systems": [
                "Problem Solving",
                "Lab Techniques",
                "Coding",
                "Software Proficiency"
            ],
            "Energy Analysis": [
                "Technical Writing",
                "Software Proficiency",
                "Research",
                "Coding"
            ],
            "Biology Analysis": [
                "Problem Solving",
                "Market Analysis",
                "Risk Assessment",
                "Mathematics"
            ],
            "Healthcare Analysis": [
                "Problem Solving",
                "Data Analysis",
                "Mathematics",
                "Lab Techniques"
            ],
            "Telecommunications Operations": [
                "Coding",
                "Research",
                "Risk Assessment",
                "Data Analysis"
            ],
            "Space Technology": [
                "Strategic Planning",
                "Data Analysis",
                "Market Analysis",
                "Risk Assessment"
            ],
            "Healthcare Planning": [
                "Lab Techniques",
                "Strategic Planning",
                "Coding",
                "Mathematics"
            ],
            "Research Consultancy": [
                "Strategic Planning",
                "Risk Assessment",
                "Software Proficiency",
                "Research"
            ]
        }
    },
    "Arts": {
        "interests": [
            "Advertising",
            "Advertising Analysis",
            "Advertising Consultancy",
            "Advertising Development",
            "Advertising Ethics",
            "Advertising Innovation",
            "Advertising Management",
            "Advertising Operations",
            "Advertising Policy",
            "Advertising Quality Control",
            "Advertising Research",
            "Advertising Sales",
            "Advertising Technology",
            "Animation",
            "Animation Analysis",
            "Animation Innovation",
            "Animation Management",
            "Animation Research",
            "Animation Sales",
            "Animation Strategy",
            "Animation Support",
            "Animation Systems",
            "Anthropology",
            "Anthropology Analysis",
            "Anthropology Education",
            "Anthropology Innovation",
            "Anthropology Management",
            "Anthropology Operations",
            "Anthropology Research",
            "Archaeology",
            "Archaeology Education",
            "Archaeology Management",
            "Archaeology Operations",
            "Archaeology Policy",
            "Archaeology Quality Control",
            "Archaeology Safety",
            "Archaeology Sales",
            "Archaeology Strategy",
            "Archaeology Support",
            "Archaeology Technology",
            "Culinary",
            "Culinary Administration",
            "Culinary Analysis",
            "Culinary Education",
            "Culinary Management",
            "Culinary Operations",
            "Culinary Planning",
            "Culinary Quality Control",
            "Culinary Research",
            "Culinary Support",
            "Culinary Systems",
            "Culinary Technology",
            "Dance",
            "Dance Analysis",
            "Dance Design",
            "Dance Development",
            "Dance Education",
            "Dance Management",
            "Dance Planning",
            "Dance Quality Control",
            "Dance Safety",
            "Dance Sales",
            "Dance Systems",
            "Design",
            "Design Analysis",
            "Design Consultancy",
            "Design Design",
            "Design Development",
            "Design Management",
            "Design Planning",
            "Design Policy",
            "Design Sales",
            "Design Technology",
            "Education",
            "Education Analysis",
            "Education Consultancy",
            "Education Design",
            "Education Innovation",
            "Education Policy",
            "Education Research",
            "Education Safety",
            "Education Sales",
            "Fashion",
            "Fashion Administration",
            "Fashion Analysis",
            "Fashion Ethics",
            "Fashion Management",
            "Fashion Policy",
            "Fashion Quality Control",
            "Fashion Safety",
            "Fashion Sales",
            "Fashion Strategy",
            "Fashion Support",
            "Fashion Systems",
            "Fine Arts",
            "Fine Arts Education",
            "Fine Arts Management",
            "Fine Arts Policy",
            "Fine Arts Quality Control",
            "Fine Arts Research",
            "Fine Arts Safety",
            "Fine Arts Sales",
            "History",
            "History Design",
            "History Education",
            "History Innovation",
            "History Management",
            "History Operations",
            "History Planning",
            "History Policy",
            "History Strategy",
            "History Systems",
            "History Technology",
            "Journalism",
            "Journalism Development",
            "Journalism Ethics",
            "Journalism Management",
            "Journalism Quality Control",
            "Journalism Safety",
            "Language",
            "Language Consultancy",
            "Language Education",
            "Language Ethics",
            "Language Quality Control",
            "Language Safety",
            "Language Sales",
            "Language Strategy",
            "Language Systems",
            "Law",
            "Law Development",
            "Law Education",
            "Law Ethics",
            "Law Innovation",
            "Law Policy",
            "Law Quality Control",
            "Law Research",
            "Law Safety",
            "Law Sales",
            "Law Support",
            "Law Technology",
            "Library Science",
            "Library Science Administration",
            "Library Science Analysis",
            "Library Science Education",
            "Library Science Operations",
            "Library Science Planning",
            "Library Science Research",
            "Library Science Strategy",
            "Library Science Systems",
            "Literature",
            "Literature Development",
            "Literature Education",
            "Literature Ethics",
            "Literature Operations",
            "Literature Quality Control",
            "Literature Research",
            "Literature Strategy",
            "Literature Systems",
            "Literature Technology",
            "Media",
            "Media Analysis",
            "Media Innovation",
            "Media Sales",
            "Media Systems",
            "Media Technology",
            "Music",
            "Music Ethics",
            "Music Innovation",
            "Music Management",
            "Music Planning",
            "Music Policy",
            "Music Safety",
            "Music Support",
            "Music Technology",
            "Performing Arts",
            "Performing Arts Administration",
            "Performing Arts Consultancy",
            "Performing Arts Design",
            "Performing Arts Development",
            "Performing Arts Planning",
            "Performing Arts Policy",
            "Performing Arts Strategy",
            "Philosophy",
            "Philosophy Analysis",
            "Philosophy Consultancy",
            "Philosophy Design",
            "Philosophy Development",
            "Philosophy Support",
            "Philosophy Systems",
            "Philosophy Technology",
            "Photography",
            "Photography Administration",
            "Photography Consultancy",
            "Photography Development",
            "Photography Education",
            "Photography Ethics",
            "Photography Innovation",
            "Photography Management",
            "Photography Planning",
            "Photography Policy",
            "Photography Quality Control",
            "Photography Research",
            "Photography Safety",
            "Psychology",
            "Psychology Administration",
            "Psychology Design",
            "Psychology Ethics",
            "Psychology Planning",
            "Psychology Research",
            "Psychology Support",
            "Public Policy",
            "Public Policy Administration",
            "Public Policy Consultancy",
            "Public Policy Development",
            "Public Policy Education",
            "Public Policy Ethics",
            "Public Policy Innovation",
            "Public Policy Management",
            "Public Policy Policy",
            "Public Policy Safety",
            "Public Policy Strategy",
            "Public Policy Support",
            "Public Policy Technology",
            "Social Work",
            "Social Work Administration",
            "Social Work Design",
            "Social Work Development",
            "Social Work Education",
            "Social Work Innovation",
            "Social Work Operations",
            "Social Work Planning",
            "Social Work Policy",
            "Social Work Quality Control",
            "Social Work Safety",
            "Social Work Sales",
            "Social Work Systems",
            "Sociology",
            "Sociology Administration",
            "Sociology Development",
            "Sociology Management",
            "Sociology Operations",
            "Sociology Planning",
            "Sociology Policy",
            "Sociology Research",
            "Sociology Support",
            "Theatre",
            "Theatre Analysis",
            "Theatre Consultancy",
            "Theatre Development",
            "Theatre Management",
            "Theatre Operations",
            "Theatre Quality Control",
            "Theatre Systems",
            "Tourism",
            "Tourism Analysis",
            "Tourism Development",
            "Tourism Education",
            "Tourism Planning",
            "Tourism Policy",
            "Tourism Support"
        ],
        "interest_skills": {
            "Design": [
                "Negotiation",
                "Artistic Expression",
                "Leadership",
                "Creative Writing"
            ],
            "Media": [
                "Leadership",
                "Communication",
                "Teamwork",
                "Creative Writing"
            ],
            "Literature": [
                "Ideation",
                "Visual Design",
                "Critical Thinking",
                "Artistic Expression"
            ],
            "History": [
                "Storytelling",
                "Critical Thinking",
                "Teamwork",
                "Communication"
            ],
            "Sociology": [
                "Aesthetics",
                "Communication",
                "Storytelling",
                "Empathy"
            ],
            "Psychology": [
                "Aesthetics",
                "Communication",
                "Visual Design",
                "Negotiation"
            ],
            "Performing Arts": [
                "Visual Design",
                "Creative Writing",
                "Negotiation",
                "Communication"
            ],
            "Fine Arts": [
                "Ideation",
                "Aesthetics",
                "Storytelling",
                "Communication"
            ],
            "Education": [
                "Teamwork",
                "Ideation",
                "Leadership",
                "Critical Thinking"
            ],
            "Law": [
                "Teamwork",
                "Public Speaking",
                "Ideation",
                "Communication"
            ],
            "Public Policy": [
                "Artistic Expression",
                "Storytelling",
                "Visual Design",
                "Communication"
            ],
            "Journalism": [
                "Empathy",
                "Public Speaking",
                "Artistic Expression",
                "Leadership"
            ],
            "Fashion": [
                "Ideation",
                "Empathy",
                "Visual Design",
                "Storytelling"
            ],
            "Culinary": [
                "Artistic Expression",
                "Communication",
                "Public Speaking",
                "Ideation"
            ],
            "Tourism": [
                "Teamwork",
                "Artistic Expression",
                "Aesthetics",
                "Communication"
            ],
            "Language": [
                "Communication",
                "Creative Writing",
                "Leadership",
                "Ideation"
            ],
            "Archaeology": [
                "Critical Thinking",
                "Storytelling",
                "Ideation",
                "Artistic Expression"
            ],
            "Anthropology": [
                "Leadership",
                "Artistic Expression",
                "Ideation",
                "Public Speaking"
            ],
            "Philosophy": [
                "Visual Design",
                "Critical Thinking",
                "Creative Writing",
                "Communication"
            ],
            "Social Work": [
                "Leadership",
                "Negotiation",
                "Empathy",
                "Public Speaking"
            ],
            "Animation": [
                "Storytelling",
                "Visual Design",
                "Communication",
                "Public Speaking"
            ],
            "Photography": [
                "Artistic Expression",
                "Aesthetics",
                "Teamwork",
                "Negotiation"
            ],
            "Music": [
                "Creative Writing",
                "Teamwork",
                "Storytelling",
                "Leadership"
            ],
            "Dance": [
                "Critical Thinking",
                "Leadership",
                "Ideation",
                "Creative Writing"
            ],
            "Theatre": [
                "Critical Thinking",
                "Artistic Expression",
                "Visual Design",
                "Empathy"
            ],
            "Advertising": [
                "Aesthetics",
                "Ideation",
                "Creative Writing",
                "Communication"
            ],
            "Library Science": [
                "Critical Thinking",
                "Leadership",
                "Negotiation",
                "Storytelling"
            ],
            "Sociology Development": [
                "Communication",
                "Leadership",
                "Teamwork",
                "Public Speaking"
            ],
            "Literature Education": [
                "Teamwork",
                "Critical Thinking",
                "Artistic Expression",
                "Storytelling"
            ],
            "Archaeology Management": [
                "Teamwork",
                "Critical Thinking",
                "Leadership",
                "Ideation"
            ],
            "Law Support": [
                "Communication",
                "Teamwork",
                "Storytelling",
                "Creative Writing"
            ],
            "Photography Innovation": [
                "Aesthetics",
                "Visual Design",
                "Public Speaking",
                "Negotiation"
            ],
            "Theatre Management": [
                "Artistic Expression",
                "Creative Writing",
                "Critical Thinking",
                "Communication"
            ],
            "Animation Innovation": [
                "Ideation",
                "Negotiation",
                "Critical Thinking",
                "Creative Writing"
            ],
            "Anthropology Operations": [
                "Aesthetics",
                "Leadership",
                "Teamwork",
                "Empathy"
            ],
            "Animation Systems": [
                "Aesthetics",
                "Public Speaking",
                "Empathy",
                "Storytelling"
            ],
            "Psychology Administration": [
                "Visual Design",
                "Leadership",
                "Creative Writing",
                "Teamwork"
            ],
            "Culinary Systems": [
                "Storytelling",
                "Empathy",
                "Creative Writing",
                "Aesthetics"
            ],
            "Education Research": [
                "Artistic Expression",
                "Aesthetics",
                "Storytelling",
                "Visual Design"
            ],
            "Animation Research": [
                "Empathy",
                "Ideation",
                "Aesthetics",
                "Communication"
            ],
            "Sociology Support": [
                "Critical Thinking",
                "Storytelling",
                "Public Speaking",
                "Artistic Expression"
            ],
            "Photography Policy": [
                "Storytelling",
                "Ideation",
                "Teamwork",
                "Artistic Expression"
            ],
            "Library Science Research": [
                "Aesthetics",
                "Ideation",
                "Public Speaking",
                "Storytelling"
            ],
            "Advertising Development": [
                "Communication",
                "Leadership",
                "Aesthetics",
                "Artistic Expression"
            ],
            "Philosophy Consultancy": [
                "Artistic Expression",
                "Negotiation",
                "Empathy",
                "Visual Design"
            ],
            "Media Technology": [
                "Storytelling",
                "Creative Writing",
                "Negotiation",
                "Ideation"
            ],
            "Fine Arts Quality Control": [
                "Public Speaking",
                "Aesthetics",
                "Communication",
                "Negotiation"
            ],
            "Animation Strategy": [
                "Negotiation",
                "Aesthetics",
                "Ideation",
                "Leadership"
            ],
            "Animation Analysis": [
                "Public Speaking",
                "Communication",
                "Teamwork",
                "Aesthetics"
            ],
            "Archaeology Strategy": [
                "Communication",
                "Creative Writing",
                "Empathy",
                "Negotiation"
            ],
            "Psychology Research": [
                "Critical Thinking",
                "Public Speaking",
                "Visual Design",
                "Creative Writing"
            ],
            "Literature Quality Control": [
                "Critical Thinking",
                "Empathy",
                "Leadership",
                "Ideation"
            ],
            "Literature Systems": [
                "Aesthetics",
                "Leadership",
                "Communication",
                "Visual Design"
            ],
            "Performing Arts Strategy": [
                "Public Speaking",
                "Visual Design",
                "Artistic Expression",
                "Storytelling"
            ],
            "Law Ethics": [
                "Creative Writing",
                "Critical Thinking",
                "Empathy",
                "Public Speaking"
            ],
            "Literature Operations": [
                "Artistic Expression",
                "Creative Writing",
                "Communication",
                "Ideation"
            ],
            "Language Ethics": [
                "Critical Thinking",
                "Artistic Expression",
                "Visual Design",
                "Storytelling"
            ],
            "Dance Analysis": [
                "Ideation",
                "Critical Thinking",
                "Leadership",
                "Visual Design"
            ],
            "Fashion Administration": [
                "Critical Thinking",
                "Communication",
                "Creative Writing",
                "Storytelling"
            ],
            "Sociology Planning": [
                "Communication",
                "Teamwork",
                "Ideation",
                "Artistic Expression"
            ],
            "Archaeology Support": [
                "Empathy",
                "Storytelling",
                "Leadership",
                "Communication"
            ],
            "Performing Arts Planning": [
                "Visual Design",
                "Aesthetics",
                "Negotiation",
                "Teamwork"
            ],
            "Media Sales": [
                "Storytelling",
                "Ideation",
                "Communication",
                "Aesthetics"
            ],
            "Dance Development": [
                "Teamwork",
                "Communication",
                "Empathy",
                "Creative Writing"
            ],
            "Fine Arts Safety": [
                "Teamwork",
                "Empathy",
                "Creative Writing",
                "Negotiation"
            ],
            "Archaeology Policy": [
                "Ideation",
                "Teamwork",
                "Storytelling",
                "Empathy"
            ],
            "Design Consultancy": [
                "Artistic Expression",
                "Ideation",
                "Empathy",
                "Communication"
            ],
            "Philosophy Analysis": [
                "Leadership",
                "Visual Design",
                "Public Speaking",
                "Teamwork"
            ],
            "Literature Development": [
                "Negotiation",
                "Critical Thinking",
                "Communication",
                "Ideation"
            ],
            "Music Planning": [
                "Creative Writing",
                "Aesthetics",
                "Communication",
                "Artistic Expression"
            ],
            "Fashion Quality Control": [
                "Communication",
                "Empathy",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Literature Strategy": [
                "Creative Writing",
                "Critical Thinking",
                "Empathy",
                "Ideation"
            ],
            "Photography Ethics": [
                "Communication",
                "Critical Thinking",
                "Public Speaking",
                "Leadership"
            ],
            "Sociology Operations": [
                "Leadership",
                "Storytelling",
                "Empathy",
                "Visual Design"
            ],
            "Media Analysis": [
                "Teamwork",
                "Public Speaking",
                "Creative Writing",
                "Communication"
            ],
            "History Technology": [
                "Artistic Expression",
                "Visual Design",
                "Leadership",
                "Storytelling"
            ],
            "Law Education": [
                "Creative Writing",
                "Artistic Expression",
                "Empathy",
                "Leadership"
            ],
            "Music Technology": [
                "Creative Writing",
                "Negotiation",
                "Critical Thinking",
                "Artistic Expression"
            ],
            "Design Design": [
                "Ideation",
                "Storytelling",
                "Communication",
                "Critical Thinking"
            ],
            "Culinary Management": [
                "Ideation",
                "Visual Design",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Photography Development": [
                "Storytelling",
                "Communication",
                "Critical Thinking",
                "Leadership"
            ],
            "Music Innovation": [
                "Visual Design",
                "Leadership",
                "Artistic Expression",
                "Creative Writing"
            ],
            "Law Sales": [
                "Leadership",
                "Artistic Expression",
                "Creative Writing",
                "Negotiation"
            ],
            "Education Design": [
                "Public Speaking",
                "Visual Design",
                "Negotiation",
                "Ideation"
            ],
            "Advertising Management": [
                "Empathy",
                "Creative Writing",
                "Storytelling",
                "Visual Design"
            ],
            "Sociology Research": [
                "Critical Thinking",
                "Aesthetics",
                "Empathy",
                "Storytelling"
            ],
            "Music Policy": [
                "Teamwork",
                "Leadership",
                "Artistic Expression",
                "Creative Writing"
            ],
            "Social Work Development": [
                "Empathy",
                "Leadership",
                "Ideation",
                "Public Speaking"
            ],
            "Design Planning": [
                "Artistic Expression",
                "Visual Design",
                "Creative Writing",
                "Communication"
            ],
            "History Management": [
                "Leadership",
                "Negotiation",
                "Aesthetics",
                "Teamwork"
            ],
            "Archaeology Operations": [
                "Teamwork",
                "Visual Design",
                "Empathy",
                "Storytelling"
            ],
            "Advertising Operations": [
                "Critical Thinking",
                "Visual Design",
                "Empathy",
                "Leadership"
            ],
            "Archaeology Sales": [
                "Negotiation",
                "Ideation",
                "Public Speaking",
                "Aesthetics"
            ],
            "Public Policy Support": [
                "Storytelling",
                "Critical Thinking",
                "Aesthetics",
                "Visual Design"
            ],
            "Law Safety": [
                "Empathy",
                "Critical Thinking",
                "Communication",
                "Ideation"
            ],
            "Education Innovation": [
                "Public Speaking",
                "Teamwork",
                "Creative Writing",
                "Storytelling"
            ],
            "Public Policy Technology": [
                "Empathy",
                "Ideation",
                "Creative Writing",
                "Leadership"
            ],
            "Library Science Operations": [
                "Leadership",
                "Visual Design",
                "Communication",
                "Empathy"
            ],
            "Theatre Development": [
                "Creative Writing",
                "Storytelling",
                "Teamwork",
                "Communication"
            ],
            "Dance Management": [
                "Artistic Expression",
                "Critical Thinking",
                "Ideation",
                "Leadership"
            ],
            "Theatre Operations": [
                "Visual Design",
                "Empathy",
                "Ideation",
                "Negotiation"
            ],
            "Performing Arts Policy": [
                "Public Speaking",
                "Aesthetics",
                "Communication",
                "Ideation"
            ],
            "Journalism Development": [
                "Visual Design",
                "Teamwork",
                "Storytelling",
                "Ideation"
            ],
            "Tourism Policy": [
                "Communication",
                "Critical Thinking",
                "Teamwork",
                "Aesthetics"
            ],
            "Fashion Support": [
                "Communication",
                "Teamwork",
                "Empathy",
                "Visual Design"
            ],
            "Photography Quality Control": [
                "Artistic Expression",
                "Ideation",
                "Negotiation",
                "Visual Design"
            ],
            "Tourism Analysis": [
                "Leadership",
                "Teamwork",
                "Storytelling",
                "Artistic Expression"
            ],
            "Journalism Ethics": [
                "Storytelling",
                "Public Speaking",
                "Empathy",
                "Communication"
            ],
            "Theatre Consultancy": [
                "Artistic Expression",
                "Communication",
                "Storytelling",
                "Creative Writing"
            ],
            "Culinary Research": [
                "Ideation",
                "Critical Thinking",
                "Creative Writing",
                "Negotiation"
            ],
            "Philosophy Design": [
                "Communication",
                "Storytelling",
                "Visual Design",
                "Artistic Expression"
            ],
            "Photography Safety": [
                "Empathy",
                "Aesthetics",
                "Visual Design",
                "Negotiation"
            ],
            "Performing Arts Consultancy": [
                "Critical Thinking",
                "Aesthetics",
                "Visual Design",
                "Ideation"
            ],
            "Education Consultancy": [
                "Leadership",
                "Artistic Expression",
                "Communication",
                "Visual Design"
            ],
            "Philosophy Technology": [
                "Aesthetics",
                "Communication",
                "Creative Writing",
                "Negotiation"
            ],
            "History Design": [
                "Storytelling",
                "Empathy",
                "Critical Thinking",
                "Visual Design"
            ],
            "Anthropology Innovation": [
                "Public Speaking",
                "Storytelling",
                "Communication",
                "Teamwork"
            ],
            "Social Work Planning": [
                "Empathy",
                "Teamwork",
                "Communication",
                "Negotiation"
            ],
            "History Systems": [
                "Public Speaking",
                "Teamwork",
                "Artistic Expression",
                "Visual Design"
            ],
            "Social Work Sales": [
                "Teamwork",
                "Storytelling",
                "Creative Writing",
                "Empathy"
            ],
            "Design Technology": [
                "Communication",
                "Aesthetics",
                "Storytelling",
                "Leadership"
            ],
            "Social Work Design": [
                "Leadership",
                "Aesthetics",
                "Artistic Expression",
                "Critical Thinking"
            ],
            "Culinary Operations": [
                "Empathy",
                "Storytelling",
                "Critical Thinking",
                "Visual Design"
            ],
            "History Innovation": [
                "Visual Design",
                "Leadership",
                "Critical Thinking",
                "Empathy"
            ],
            "Tourism Support": [
                "Public Speaking",
                "Critical Thinking",
                "Aesthetics",
                "Creative Writing"
            ],
            "Literature Ethics": [
                "Ideation",
                "Empathy",
                "Creative Writing",
                "Teamwork"
            ],
            "Design Management": [
                "Ideation",
                "Artistic Expression",
                "Aesthetics",
                "Communication"
            ],
            "Language Quality Control": [
                "Artistic Expression",
                "Creative Writing",
                "Public Speaking",
                "Leadership"
            ],
            "Tourism Planning": [
                "Communication",
                "Public Speaking",
                "Empathy",
                "Leadership"
            ],
            "Social Work Administration": [
                "Public Speaking",
                "Artistic Expression",
                "Ideation",
                "Negotiation"
            ],
            "Dance Sales": [
                "Communication",
                "Leadership",
                "Visual Design",
                "Creative Writing"
            ],
            "Anthropology Research": [
                "Visual Design",
                "Communication",
                "Creative Writing",
                "Critical Thinking"
            ],
            "Music Ethics": [
                "Visual Design",
                "Negotiation",
                "Public Speaking",
                "Storytelling"
            ],
            "Advertising Innovation": [
                "Empathy",
                "Critical Thinking",
                "Leadership",
                "Storytelling"
            ],
            "Language Safety": [
                "Empathy",
                "Public Speaking",
                "Teamwork",
                "Communication"
            ],
            "Advertising Quality Control": [
                "Aesthetics",
                "Visual Design",
                "Leadership",
                "Creative Writing"
            ],
            "Social Work Operations": [
                "Artistic Expression",
                "Ideation",
                "Storytelling",
                "Critical Thinking"
            ],
            "Advertising Ethics": [
                "Teamwork",
                "Empathy",
                "Visual Design",
                "Communication"
            ],
            "Public Policy Safety": [
                "Communication",
                "Negotiation",
                "Leadership",
                "Creative Writing"
            ],
            "Fine Arts Policy": [
                "Critical Thinking",
                "Communication",
                "Public Speaking",
                "Visual Design"
            ],
            "History Planning": [
                "Creative Writing",
                "Teamwork",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Photography Planning": [
                "Artistic Expression",
                "Creative Writing",
                "Aesthetics",
                "Ideation"
            ],
            "Philosophy Support": [
                "Ideation",
                "Negotiation",
                "Empathy",
                "Artistic Expression"
            ],
            "Literature Research": [
                "Public Speaking",
                "Storytelling",
                "Aesthetics",
                "Negotiation"
            ],
            "Social Work Education": [
                "Aesthetics",
                "Creative Writing",
                "Communication",
                "Empathy"
            ],
            "Theatre Systems": [
                "Public Speaking",
                "Negotiation",
                "Empathy",
                "Creative Writing"
            ],
            "Language Consultancy": [
                "Teamwork",
                "Creative Writing",
                "Communication",
                "Public Speaking"
            ],
            "Social Work Systems": [
                "Negotiation",
                "Teamwork",
                "Aesthetics",
                "Leadership"
            ],
            "Design Sales": [
                "Creative Writing",
                "Aesthetics",
                "Artistic Expression",
                "Storytelling"
            ],
            "Language Systems": [
                "Ideation",
                "Communication",
                "Public Speaking",
                "Storytelling"
            ],
            "Language Sales": [
                "Communication",
                "Visual Design",
                "Critical Thinking",
                "Aesthetics"
            ],
            "Public Policy Strategy": [
                "Critical Thinking",
                "Leadership",
                "Negotiation",
                "Ideation"
            ],
            "Animation Sales": [
                "Visual Design",
                "Negotiation",
                "Leadership",
                "Critical Thinking"
            ],
            "Media Innovation": [
                "Communication",
                "Teamwork",
                "Public Speaking",
                "Empathy"
            ],
            "Fashion Management": [
                "Leadership",
                "Storytelling",
                "Ideation",
                "Visual Design"
            ],
            "Library Science Strategy": [
                "Artistic Expression",
                "Communication",
                "Critical Thinking",
                "Negotiation"
            ],
            "Public Policy Innovation": [
                "Communication",
                "Visual Design",
                "Artistic Expression",
                "Aesthetics"
            ],
            "Education Sales": [
                "Leadership",
                "Empathy",
                "Creative Writing",
                "Artistic Expression"
            ],
            "Social Work Quality Control": [
                "Visual Design",
                "Creative Writing",
                "Teamwork",
                "Artistic Expression"
            ],
            "Performing Arts Design": [
                "Communication",
                "Ideation",
                "Storytelling",
                "Teamwork"
            ],
            "Law Development": [
                "Teamwork",
                "Storytelling",
                "Public Speaking",
                "Leadership"
            ],
            "Public Policy Policy": [
                "Creative Writing",
                "Communication",
                "Teamwork",
                "Leadership"
            ],
            "Education Policy": [
                "Visual Design",
                "Leadership",
                "Creative Writing",
                "Aesthetics"
            ],
            "Library Science Education": [
                "Teamwork",
                "Leadership",
                "Aesthetics",
                "Storytelling"
            ],
            "Library Science Administration": [
                "Aesthetics",
                "Leadership",
                "Creative Writing",
                "Communication"
            ],
            "Culinary Administration": [
                "Negotiation",
                "Empathy",
                "Artistic Expression",
                "Creative Writing"
            ],
            "Psychology Design": [
                "Artistic Expression",
                "Public Speaking",
                "Teamwork",
                "Critical Thinking"
            ],
            "Dance Safety": [
                "Empathy",
                "Negotiation",
                "Public Speaking",
                "Ideation"
            ],
            "Theatre Quality Control": [
                "Communication",
                "Teamwork",
                "Ideation",
                "Visual Design"
            ],
            "Performing Arts Administration": [
                "Ideation",
                "Critical Thinking",
                "Leadership",
                "Teamwork"
            ],
            "History Education": [
                "Ideation",
                "Empathy",
                "Creative Writing",
                "Storytelling"
            ],
            "Photography Consultancy": [
                "Negotiation",
                "Critical Thinking",
                "Public Speaking",
                "Communication"
            ],
            "Fashion Ethics": [
                "Visual Design",
                "Storytelling",
                "Critical Thinking",
                "Public Speaking"
            ],
            "Fine Arts Education": [
                "Negotiation",
                "Communication",
                "Public Speaking",
                "Artistic Expression"
            ],
            "Dance Design": [
                "Public Speaking",
                "Storytelling",
                "Leadership",
                "Ideation"
            ],
            "Dance Quality Control": [
                "Visual Design",
                "Negotiation",
                "Teamwork",
                "Artistic Expression"
            ],
            "Psychology Support": [
                "Storytelling",
                "Negotiation",
                "Creative Writing",
                "Artistic Expression"
            ],
            "Culinary Support": [
                "Teamwork",
                "Aesthetics",
                "Creative Writing",
                "Artistic Expression"
            ],
            "Advertising Research": [
                "Teamwork",
                "Ideation",
                "Leadership",
                "Negotiation"
            ],
            "Advertising Technology": [
                "Visual Design",
                "Public Speaking",
                "Leadership",
                "Artistic Expression"
            ],
            "Dance Planning": [
                "Creative Writing",
                "Negotiation",
                "Empathy",
                "Public Speaking"
            ],
            "Archaeology Safety": [
                "Critical Thinking",
                "Negotiation",
                "Leadership",
                "Creative Writing"
            ],
            "Journalism Safety": [
                "Storytelling",
                "Ideation",
                "Public Speaking",
                "Teamwork"
            ],
            "Psychology Ethics": [
                "Aesthetics",
                "Leadership",
                "Creative Writing",
                "Empathy"
            ],
            "Photography Management": [
                "Public Speaking",
                "Leadership",
                "Negotiation",
                "Visual Design"
            ],
            "Anthropology Management": [
                "Empathy",
                "Critical Thinking",
                "Leadership",
                "Teamwork"
            ],
            "Public Policy Administration": [
                "Ideation",
                "Artistic Expression",
                "Negotiation",
                "Communication"
            ],
            "Media Systems": [
                "Teamwork",
                "Creative Writing",
                "Aesthetics",
                "Empathy"
            ],
            "Dance Systems": [
                "Artistic Expression",
                "Empathy",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Library Science Analysis": [
                "Teamwork",
                "Critical Thinking",
                "Aesthetics",
                "Artistic Expression"
            ],
            "Fine Arts Research": [
                "Negotiation",
                "Public Speaking",
                "Artistic Expression",
                "Visual Design"
            ],
            "Photography Research": [
                "Visual Design",
                "Creative Writing",
                "Aesthetics",
                "Negotiation"
            ],
            "Education Analysis": [
                "Teamwork",
                "Ideation",
                "Creative Writing",
                "Storytelling"
            ],
            "Dance Education": [
                "Communication",
                "Creative Writing",
                "Negotiation",
                "Ideation"
            ],
            "Social Work Policy": [
                "Storytelling",
                "Empathy",
                "Leadership",
                "Communication"
            ],
            "History Strategy": [
                "Public Speaking",
                "Visual Design",
                "Critical Thinking",
                "Negotiation"
            ],
            "Culinary Planning": [
                "Storytelling",
                "Empathy",
                "Critical Thinking",
                "Public Speaking"
            ],
            "Advertising Sales": [
                "Negotiation",
                "Communication",
                "Visual Design",
                "Storytelling"
            ],
            "Journalism Management": [
                "Visual Design",
                "Ideation",
                "Public Speaking",
                "Communication"
            ],
            "Animation Support": [
                "Negotiation",
                "Artistic Expression",
                "Empathy",
                "Aesthetics"
            ],
            "Anthropology Education": [
                "Aesthetics",
                "Visual Design",
                "Ideation",
                "Communication"
            ],
            "Culinary Quality Control": [
                "Negotiation",
                "Leadership",
                "Creative Writing",
                "Visual Design"
            ],
            "Fine Arts Management": [
                "Negotiation",
                "Public Speaking",
                "Empathy",
                "Communication"
            ],
            "Law Research": [
                "Creative Writing",
                "Teamwork",
                "Aesthetics",
                "Public Speaking"
            ],
            "Photography Administration": [
                "Negotiation",
                "Public Speaking",
                "Artistic Expression",
                "Teamwork"
            ],
            "Literature Technology": [
                "Ideation",
                "Leadership",
                "Artistic Expression",
                "Negotiation"
            ],
            "Fashion Policy": [
                "Empathy",
                "Visual Design",
                "Creative Writing",
                "Public Speaking"
            ],
            "Education Safety": [
                "Creative Writing",
                "Public Speaking",
                "Empathy",
                "Teamwork"
            ],
            "Public Policy Education": [
                "Ideation",
                "Empathy",
                "Leadership",
                "Communication"
            ],
            "Culinary Analysis": [
                "Teamwork",
                "Aesthetics",
                "Critical Thinking",
                "Artistic Expression"
            ],
            "Design Development": [
                "Public Speaking",
                "Aesthetics",
                "Creative Writing",
                "Artistic Expression"
            ],
            "Law Policy": [
                "Negotiation",
                "Public Speaking",
                "Storytelling",
                "Creative Writing"
            ],
            "Music Management": [
                "Artistic Expression",
                "Visual Design",
                "Critical Thinking",
                "Negotiation"
            ],
            "Library Science Systems": [
                "Public Speaking",
                "Ideation",
                "Visual Design",
                "Critical Thinking"
            ],
            "Music Support": [
                "Teamwork",
                "Critical Thinking",
                "Communication",
                "Public Speaking"
            ],
            "Psychology Planning": [
                "Ideation",
                "Leadership",
                "Teamwork",
                "Public Speaking"
            ],
            "Public Policy Development": [
                "Visual Design",
                "Negotiation",
                "Public Speaking",
                "Empathy"
            ],
            "Tourism Education": [
                "Visual Design",
                "Storytelling",
                "Leadership",
                "Public Speaking"
            ],
            "Fashion Systems": [
                "Ideation",
                "Critical Thinking",
                "Leadership",
                "Communication"
            ],
            "Photography Education": [
                "Communication",
                "Leadership",
                "Creative Writing",
                "Negotiation"
            ],
            "Design Policy": [
                "Storytelling",
                "Critical Thinking",
                "Communication",
                "Negotiation"
            ],
            "Social Work Innovation": [
                "Artistic Expression",
                "Teamwork",
                "Visual Design",
                "Ideation"
            ],
            "Philosophy Development": [
                "Leadership",
                "Storytelling",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Law Innovation": [
                "Empathy",
                "Public Speaking",
                "Critical Thinking",
                "Aesthetics"
            ],
            "Language Education": [
                "Empathy",
                "Visual Design",
                "Aesthetics",
                "Storytelling"
            ],
            "Anthropology Analysis": [
                "Creative Writing",
                "Storytelling",
                "Empathy",
                "Negotiation"
            ],
            "Law Quality Control": [
                "Empathy",
                "Ideation",
                "Teamwork",
                "Negotiation"
            ],
            "Library Science Planning": [
                "Creative Writing",
                "Empathy",
                "Critical Thinking",
                "Communication"
            ],
            "Theatre Analysis": [
                "Visual Design",
                "Ideation",
                "Aesthetics",
                "Communication"
            ],
            "History Policy": [
                "Communication",
                "Negotiation",
                "Visual Design",
                "Public Speaking"
            ],
            "Animation Management": [
                "Aesthetics",
                "Teamwork",
                "Leadership",
                "Empathy"
            ],
            "Fashion Safety": [
                "Communication",
                "Teamwork",
                "Public Speaking",
                "Storytelling"
            ],
            "History Operations": [
                "Aesthetics",
                "Artistic Expression",
                "Leadership",
                "Creative Writing"
            ],
            "Advertising Analysis": [
                "Negotiation",
                "Communication",
                "Public Speaking",
                "Visual Design"
            ],
            "Public Policy Management": [
                "Storytelling",
                "Negotiation",
                "Aesthetics",
                "Teamwork"
            ],
            "Archaeology Technology": [
                "Communication",
                "Artistic Expression",
                "Aesthetics",
                "Leadership"
            ],
            "Archaeology Quality Control": [
                "Ideation",
                "Communication",
                "Teamwork",
                "Visual Design"
            ],
            "Design Analysis": [
                "Public Speaking",
                "Storytelling",
                "Empathy",
                "Communication"
            ],
            "Performing Arts Development": [
                "Communication",
                "Leadership",
                "Visual Design",
                "Public Speaking"
            ],
            "Language Strategy": [
                "Visual Design",
                "Leadership",
                "Empathy",
                "Creative Writing"
            ],
            "Public Policy Consultancy": [
                "Empathy",
                "Leadership",
                "Creative Writing",
                "Public Speaking"
            ],
            "Sociology Administration": [
                "Visual Design",
                "Negotiation",
                "Ideation",
                "Storytelling"
            ],
            "Tourism Development": [
                "Public Speaking",
                "Aesthetics",
                "Artistic Expression",
                "Critical Thinking"
            ],
            "Culinary Education": [
                "Public Speaking",
                "Empathy",
                "Leadership",
                "Critical Thinking"
            ],
            "Fashion Sales": [
                "Ideation",
                "Teamwork",
                "Artistic Expression",
                "Negotiation"
            ],
            "Culinary Technology": [
                "Communication",
                "Visual Design",
                "Ideation",
                "Negotiation"
            ],
            "Fashion Strategy": [
                "Visual Design",
                "Storytelling",
                "Creative Writing",
                "Ideation"
            ],
            "Archaeology Education": [
                "Leadership",
                "Communication",
                "Empathy",
                "Critical Thinking"
            ],
            "Fine Arts Sales": [
                "Empathy",
                "Storytelling",
                "Creative Writing",
                "Teamwork"
            ],
            "Advertising Policy": [
                "Negotiation",
                "Critical Thinking",
                "Empathy",
                "Aesthetics"
            ],
            "Social Work Safety": [
                "Negotiation",
                "Teamwork",
                "Visual Design",
                "Empathy"
            ],
            "Music Safety": [
                "Storytelling",
                "Visual Design",
                "Public Speaking",
                "Teamwork"
            ],
            "Public Policy Ethics": [
                "Critical Thinking",
                "Teamwork",
                "Visual Design",
                "Leadership"
            ],
            "Advertising Consultancy": [
                "Critical Thinking",
                "Communication",
                "Negotiation",
                "Ideation"
            ],
            "Sociology Policy": [
                "Creative Writing",
                "Visual Design",
                "Leadership",
                "Storytelling"
            ],
            "Sociology Management": [
                "Empathy",
                "Creative Writing",
                "Aesthetics",
                "Storytelling"
            ],
            "Fashion Analysis": [
                "Creative Writing",
                "Negotiation",
                "Artistic Expression",
                "Teamwork"
            ],
            "Law Technology": [
                "Public Speaking",
                "Empathy",
                "Ideation",
                "Artistic Expression"
            ],
            "Journalism Quality Control": [
                "Communication",
                "Empathy",
                "Creative Writing",
                "Teamwork"
            ],
            "Philosophy Systems": [
                "Critical Thinking",
                "Empathy",
                "Creative Writing",
                "Communication"
            ]
        }
    },
    "Commerce": {
        "interests": [
            "Accounting",
            "Accounting Administration",
            "Accounting Consultancy",
            "Accounting Design",
            "Accounting Development",
            "Accounting Education",
            "Accounting Innovation",
            "Accounting Research",
            "Accounting Strategy",
            "Accounting Systems",
            "Actuarial",
            "Actuarial Analysis",
            "Actuarial Consultancy",
            "Actuarial Development",
            "Actuarial Operations",
            "Actuarial Planning",
            "Actuarial Support",
            "Actuarial Technology",
            "Agribusiness",
            "Agribusiness Administration",
            "Agribusiness Development",
            "Agribusiness Ethics",
            "Agribusiness Innovation",
            "Agribusiness Management",
            "Agribusiness Operations",
            "Agribusiness Planning",
            "Agribusiness Policy",
            "Agribusiness Research",
            "Agribusiness Sales",
            "Agribusiness Strategy",
            "Agribusiness Support",
            "Agribusiness Technology",
            "Audit",
            "Audit Consultancy",
            "Audit Development",
            "Audit Education",
            "Audit Management",
            "Audit Planning",
            "Audit Policy",
            "Audit Safety",
            "Audit Systems",
            "Banking",
            "Banking Development",
            "Banking Education",
            "Banking Ethics",
            "Banking Innovation",
            "Banking Management",
            "Banking Sales",
            "Banking Strategy",
            "Banking Systems",
            "Banking Technology",
            "Business",
            "Business Administration",
            "Business Analysis",
            "Business Consultancy",
            "Business Design",
            "Business Ethics",
            "Business Operations",
            "Business Planning",
            "Business Policy",
            "Business Quality Control",
            "Business Safety",
            "Business Strategy",
            "Business Support",
            "Business Technology",
            "Corporate",
            "Corporate Development",
            "Corporate Management",
            "Corporate Planning",
            "Corporate Strategy",
            "Corporate Support",
            "Corporate Systems",
            "E-commerce",
            "E-commerce Administration",
            "E-commerce Analysis",
            "E-commerce Education",
            "E-commerce Research",
            "E-commerce Sales",
            "E-commerce Systems",
            "Economics",
            "Economics Education",
            "Economics Planning",
            "Economics Research",
            "Economics Sales",
            "Economics Systems",
            "Entrepreneurship",
            "Entrepreneurship Design",
            "Entrepreneurship Development",
            "Entrepreneurship Management",
            "Entrepreneurship Operations",
            "Entrepreneurship Planning",
            "Entrepreneurship Policy",
            "Entrepreneurship Quality Control",
            "Entrepreneurship Safety",
            "Entrepreneurship Sales",
            "Entrepreneurship Support",
            "Entrepreneurship Technology",
            "Finance",
            "Finance Consultancy",
            "Finance Design",
            "Finance Education",
            "Finance Ethics",
            "Finance Innovation",
            "Finance Policy",
            "Finance Systems",
            "Finance Technology",
            "Hospitality",
            "Hospitality Analysis",
            "Hospitality Design",
            "Hospitality Ethics",
            "Hospitality Management",
            "Hospitality Policy",
            "Hospitality Sales",
            "Hospitality Support",
            "Hospitality Systems",
            "Human Resources",
            "Human Resources Design",
            "Human Resources Management",
            "Human Resources Operations",
            "Human Resources Planning",
            "Human Resources Quality Control",
            "Human Resources Sales",
            "Human Resources Support",
            "Insurance",
            "Insurance Education",
            "Insurance Ethics",
            "Insurance Innovation",
            "Insurance Management",
            "Insurance Planning",
            "Insurance Policy",
            "Insurance Research",
            "Insurance Sales",
            "Investment",
            "Investment Analysis",
            "Investment Development",
            "Investment Innovation",
            "Investment Management",
            "Investment Operations",
            "Investment Policy",
            "Investment Safety",
            "Investment Sales",
            "Investment Technology",
            "Logistics",
            "Logistics Consultancy",
            "Logistics Development",
            "Logistics Education",
            "Logistics Policy",
            "Logistics Research",
            "Logistics Safety",
            "Logistics Strategy",
            "Logistics Support",
            "Logistics Technology",
            "Management",
            "Management Innovation",
            "Management Operations",
            "Management Planning",
            "Management Quality Control",
            "Management Research",
            "Management Support",
            "Management Technology",
            "Marketing",
            "Marketing Administration",
            "Marketing Development",
            "Marketing Ethics",
            "Marketing Management",
            "Marketing Policy",
            "Marketing Quality Control",
            "Marketing Research",
            "Marketing Safety",
            "Marketing Sales",
            "Marketing Strategy",
            "Marketing Support",
            "Marketing Technology",
            "Public Relations",
            "Public Relations Development",
            "Public Relations Management",
            "Public Relations Planning",
            "Public Relations Policy",
            "Public Relations Research",
            "Public Relations Safety",
            "Public Relations Sales",
            "Public Relations Strategy",
            "Public Relations Support",
            "Public Relations Systems",
            "Public Relations Technology",
            "Real Estate",
            "Real Estate Analysis",
            "Real Estate Ethics",
            "Real Estate Innovation",
            "Real Estate Management",
            "Real Estate Safety",
            "Real Estate Support",
            "Real Estate Technology",
            "Retail",
            "Retail Administration",
            "Retail Consultancy",
            "Retail Development",
            "Retail Management",
            "Retail Operations",
            "Retail Planning",
            "Retail Policy",
            "Retail Research",
            "Retail Sales",
            "Retail Strategy",
            "Retail Support",
            "Retail Systems",
            "Retail Technology",
            "Stock Market",
            "Stock Market Analysis",
            "Stock Market Consultancy",
            "Stock Market Education",
            "Stock Market Innovation",
            "Stock Market Operations",
            "Stock Market Policy",
            "Stock Market Safety",
            "Stock Market Systems",
            "Supply Chain",
            "Supply Chain Administration",
            "Supply Chain Design",
            "Supply Chain Development",
            "Supply Chain Education",
            "Supply Chain Ethics",
            "Supply Chain Management",
            "Supply Chain Operations",
            "Supply Chain Policy",
            "Supply Chain Quality Control",
            "Supply Chain Strategy",
            "Taxation",
            "Taxation Analysis",
            "Taxation Innovation",
            "Taxation Management",
            "Taxation Planning",
            "Taxation Policy",
            "Taxation Sales",
            "Taxation Systems",
            "Taxation Technology",
            "Trade",
            "Trade Design",
            "Trade Education",
            "Trade Operations",
            "Trade Planning",
            "Trade Quality Control",
            "Trade Research",
            "Trade Sales",
            "Trade Support",
            "Trade Systems",
            "Trade Technology",
            "Venture Capital",
            "Venture Capital Consultancy",
            "Venture Capital Design",
            "Venture Capital Ethics",
            "Venture Capital Innovation",
            "Venture Capital Management",
            "Venture Capital Operations",
            "Venture Capital Planning",
            "Venture Capital Policy",
            "Venture Capital Quality Control",
            "Venture Capital Sales",
            "Venture Capital Strategy",
            "Venture Capital Support"
        ],
        "interest_skills": {
            "Finance": [
                "Leadership",
                "Empathy",
                "Research",
                "Negotiation"
            ],
            "Accounting": [
                "Research",
                "Communication",
                "Risk Assessment",
                "Strategic Planning"
            ],
            "Management": [
                "Risk Assessment",
                "Teamwork",
                "Financial Literacy",
                "Empathy"
            ],
            "Marketing": [
                "Research",
                "Risk Assessment",
                "Empathy",
                "Teamwork"
            ],
            "Banking": [
                "Financial Literacy",
                "Negotiation",
                "Market Analysis",
                "Strategic Planning"
            ],
            "Economics": [
                "Risk Assessment",
                "Leadership",
                "Teamwork",
                "Communication"
            ],
            "Business": [
                "Risk Assessment",
                "Problem Solving",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Logistics": [
                "Problem Solving",
                "Negotiation",
                "Empathy",
                "Strategic Planning"
            ],
            "Human Resources": [
                "Strategic Planning",
                "Teamwork",
                "Negotiation",
                "Communication"
            ],
            "Insurance": [
                "Market Analysis",
                "Risk Assessment",
                "Communication",
                "Problem Solving"
            ],
            "Real Estate": [
                "Empathy",
                "Teamwork",
                "Research",
                "Problem Solving"
            ],
            "Retail": [
                "Teamwork",
                "Strategic Planning",
                "Communication",
                "Empathy"
            ],
            "Trade": [
                "Public Speaking",
                "Research",
                "Communication",
                "Leadership"
            ],
            "Audit": [
                "Market Analysis",
                "Risk Assessment",
                "Teamwork",
                "Leadership"
            ],
            "Taxation": [
                "Public Speaking",
                "Leadership",
                "Problem Solving",
                "Market Analysis"
            ],
            "Investment": [
                "Teamwork",
                "Problem Solving",
                "Research",
                "Critical Thinking"
            ],
            "Entrepreneurship": [
                "Negotiation",
                "Research",
                "Leadership",
                "Problem Solving"
            ],
            "E-commerce": [
                "Communication",
                "Critical Thinking",
                "Research",
                "Public Speaking"
            ],
            "Supply Chain": [
                "Teamwork",
                "Empathy",
                "Negotiation",
                "Research"
            ],
            "Corporate": [
                "Financial Literacy",
                "Empathy",
                "Teamwork",
                "Negotiation"
            ],
            "Public Relations": [
                "Teamwork",
                "Problem Solving",
                "Public Speaking",
                "Risk Assessment"
            ],
            "Actuarial": [
                "Leadership",
                "Communication",
                "Strategic Planning",
                "Financial Literacy"
            ],
            "Stock Market": [
                "Problem Solving",
                "Financial Literacy",
                "Strategic Planning",
                "Communication"
            ],
            "Venture Capital": [
                "Public Speaking",
                "Communication",
                "Leadership",
                "Negotiation"
            ],
            "Hospitality": [
                "Empathy",
                "Critical Thinking",
                "Risk Assessment",
                "Teamwork"
            ],
            "Agribusiness": [
                "Empathy",
                "Market Analysis",
                "Communication",
                "Negotiation"
            ],
            "Retail Strategy": [
                "Critical Thinking",
                "Market Analysis",
                "Public Speaking",
                "Financial Literacy"
            ],
            "Business Policy": [
                "Leadership",
                "Negotiation",
                "Public Speaking",
                "Strategic Planning"
            ],
            "Accounting Development": [
                "Financial Literacy",
                "Leadership",
                "Risk Assessment",
                "Market Analysis"
            ],
            "Taxation Analysis": [
                "Leadership",
                "Research",
                "Financial Literacy",
                "Critical Thinking"
            ],
            "Human Resources Quality Control": [
                "Market Analysis",
                "Strategic Planning",
                "Financial Literacy",
                "Empathy"
            ],
            "Agribusiness Sales": [
                "Critical Thinking",
                "Strategic Planning",
                "Empathy",
                "Financial Literacy"
            ],
            "Taxation Management": [
                "Negotiation",
                "Market Analysis",
                "Leadership",
                "Risk Assessment"
            ],
            "Real Estate Innovation": [
                "Empathy",
                "Market Analysis",
                "Communication",
                "Financial Literacy"
            ],
            "Stock Market Consultancy": [
                "Strategic Planning",
                "Problem Solving",
                "Communication",
                "Public Speaking"
            ],
            "Taxation Sales": [
                "Market Analysis",
                "Empathy",
                "Risk Assessment",
                "Research"
            ],
            "Economics Education": [
                "Communication",
                "Strategic Planning",
                "Risk Assessment",
                "Teamwork"
            ],
            "Retail Sales": [
                "Empathy",
                "Market Analysis",
                "Critical Thinking",
                "Negotiation"
            ],
            "Trade Sales": [
                "Empathy",
                "Problem Solving",
                "Critical Thinking",
                "Strategic Planning"
            ],
            "Retail Planning": [
                "Empathy",
                "Public Speaking",
                "Strategic Planning",
                "Leadership"
            ],
            "Public Relations Planning": [
                "Market Analysis",
                "Critical Thinking",
                "Communication",
                "Problem Solving"
            ],
            "Agribusiness Ethics": [
                "Market Analysis",
                "Empathy",
                "Financial Literacy",
                "Public Speaking"
            ],
            "E-commerce Sales": [
                "Public Speaking",
                "Strategic Planning",
                "Critical Thinking",
                "Financial Literacy"
            ],
            "Hospitality Analysis": [
                "Problem Solving",
                "Strategic Planning",
                "Financial Literacy",
                "Risk Assessment"
            ],
            "Marketing Safety": [
                "Financial Literacy",
                "Teamwork",
                "Empathy",
                "Critical Thinking"
            ],
            "Audit Education": [
                "Leadership",
                "Critical Thinking",
                "Financial Literacy",
                "Teamwork"
            ],
            "Entrepreneurship Support": [
                "Public Speaking",
                "Leadership",
                "Risk Assessment",
                "Empathy"
            ],
            "Entrepreneurship Policy": [
                "Teamwork",
                "Leadership",
                "Public Speaking",
                "Critical Thinking"
            ],
            "Retail Systems": [
                "Research",
                "Communication",
                "Financial Literacy",
                "Leadership"
            ],
            "Corporate Support": [
                "Problem Solving",
                "Empathy",
                "Market Analysis",
                "Risk Assessment"
            ],
            "Investment Innovation": [
                "Problem Solving",
                "Strategic Planning",
                "Communication",
                "Teamwork"
            ],
            "Banking Education": [
                "Financial Literacy",
                "Research",
                "Empathy",
                "Risk Assessment"
            ],
            "Accounting Research": [
                "Public Speaking",
                "Research",
                "Negotiation",
                "Problem Solving"
            ],
            "Public Relations Strategy": [
                "Public Speaking",
                "Critical Thinking",
                "Research",
                "Empathy"
            ],
            "Investment Technology": [
                "Leadership",
                "Risk Assessment",
                "Research",
                "Strategic Planning"
            ],
            "Public Relations Technology": [
                "Critical Thinking",
                "Market Analysis",
                "Strategic Planning",
                "Communication"
            ],
            "Logistics Technology": [
                "Strategic Planning",
                "Public Speaking",
                "Problem Solving",
                "Market Analysis"
            ],
            "Entrepreneurship Safety": [
                "Strategic Planning",
                "Research",
                "Market Analysis",
                "Teamwork"
            ],
            "Agribusiness Technology": [
                "Negotiation",
                "Leadership",
                "Market Analysis",
                "Public Speaking"
            ],
            "Retail Operations": [
                "Leadership",
                "Financial Literacy",
                "Problem Solving",
                "Market Analysis"
            ],
            "Investment Operations": [
                "Financial Literacy",
                "Problem Solving",
                "Communication",
                "Risk Assessment"
            ],
            "Stock Market Policy": [
                "Strategic Planning",
                "Negotiation",
                "Public Speaking",
                "Problem Solving"
            ],
            "E-commerce Education": [
                "Risk Assessment",
                "Communication",
                "Research",
                "Strategic Planning"
            ],
            "Human Resources Sales": [
                "Risk Assessment",
                "Strategic Planning",
                "Financial Literacy",
                "Critical Thinking"
            ],
            "Investment Sales": [
                "Empathy",
                "Risk Assessment",
                "Strategic Planning",
                "Public Speaking"
            ],
            "Retail Administration": [
                "Strategic Planning",
                "Empathy",
                "Market Analysis",
                "Leadership"
            ],
            "Investment Safety": [
                "Problem Solving",
                "Leadership",
                "Strategic Planning",
                "Critical Thinking"
            ],
            "Stock Market Safety": [
                "Market Analysis",
                "Empathy",
                "Critical Thinking",
                "Research"
            ],
            "Economics Sales": [
                "Leadership",
                "Financial Literacy",
                "Communication",
                "Strategic Planning"
            ],
            "Logistics Safety": [
                "Negotiation",
                "Public Speaking",
                "Teamwork",
                "Communication"
            ],
            "E-commerce Systems": [
                "Communication",
                "Leadership",
                "Empathy",
                "Financial Literacy"
            ],
            "Banking Ethics": [
                "Communication",
                "Research",
                "Financial Literacy",
                "Negotiation"
            ],
            "Insurance Sales": [
                "Research",
                "Leadership",
                "Market Analysis",
                "Teamwork"
            ],
            "Retail Support": [
                "Negotiation",
                "Problem Solving",
                "Critical Thinking",
                "Public Speaking"
            ],
            "Investment Policy": [
                "Negotiation",
                "Teamwork",
                "Public Speaking",
                "Communication"
            ],
            "Banking Technology": [
                "Market Analysis",
                "Problem Solving",
                "Critical Thinking",
                "Risk Assessment"
            ],
            "Supply Chain Quality Control": [
                "Problem Solving",
                "Research",
                "Financial Literacy",
                "Market Analysis"
            ],
            "Public Relations Safety": [
                "Problem Solving",
                "Leadership",
                "Public Speaking",
                "Empathy"
            ],
            "Marketing Administration": [
                "Risk Assessment",
                "Public Speaking",
                "Communication",
                "Negotiation"
            ],
            "Venture Capital Ethics": [
                "Teamwork",
                "Financial Literacy",
                "Critical Thinking",
                "Negotiation"
            ],
            "Stock Market Operations": [
                "Risk Assessment",
                "Market Analysis",
                "Empathy",
                "Problem Solving"
            ],
            "Marketing Quality Control": [
                "Critical Thinking",
                "Research",
                "Communication",
                "Financial Literacy"
            ],
            "Accounting Education": [
                "Critical Thinking",
                "Negotiation",
                "Research",
                "Public Speaking"
            ],
            "Business Safety": [
                "Negotiation",
                "Problem Solving",
                "Communication",
                "Strategic Planning"
            ],
            "Business Design": [
                "Financial Literacy",
                "Problem Solving",
                "Teamwork",
                "Research"
            ],
            "Management Support": [
                "Negotiation",
                "Communication",
                "Public Speaking",
                "Research"
            ],
            "E-commerce Research": [
                "Financial Literacy",
                "Strategic Planning",
                "Market Analysis",
                "Empathy"
            ],
            "Taxation Systems": [
                "Research",
                "Strategic Planning",
                "Empathy",
                "Problem Solving"
            ],
            "Audit Management": [
                "Critical Thinking",
                "Research",
                "Problem Solving",
                "Market Analysis"
            ],
            "Marketing Technology": [
                "Research",
                "Communication",
                "Market Analysis",
                "Leadership"
            ],
            "Real Estate Safety": [
                "Problem Solving",
                "Risk Assessment",
                "Communication",
                "Public Speaking"
            ],
            "Corporate Systems": [
                "Strategic Planning",
                "Risk Assessment",
                "Communication",
                "Public Speaking"
            ],
            "Venture Capital Sales": [
                "Risk Assessment",
                "Leadership",
                "Communication",
                "Critical Thinking"
            ],
            "Human Resources Management": [
                "Public Speaking",
                "Empathy",
                "Negotiation",
                "Research"
            ],
            "Marketing Policy": [
                "Leadership",
                "Research",
                "Risk Assessment",
                "Strategic Planning"
            ],
            "Entrepreneurship Planning": [
                "Research",
                "Communication",
                "Leadership",
                "Problem Solving"
            ],
            "Hospitality Management": [
                "Public Speaking",
                "Negotiation",
                "Communication",
                "Strategic Planning"
            ],
            "Logistics Education": [
                "Negotiation",
                "Financial Literacy",
                "Communication",
                "Teamwork"
            ],
            "Supply Chain Design": [
                "Problem Solving",
                "Strategic Planning",
                "Teamwork",
                "Market Analysis"
            ],
            "Supply Chain Education": [
                "Negotiation",
                "Public Speaking",
                "Leadership",
                "Empathy"
            ],
            "Insurance Education": [
                "Teamwork",
                "Critical Thinking",
                "Communication",
                "Problem Solving"
            ],
            "Logistics Consultancy": [
                "Risk Assessment",
                "Critical Thinking",
                "Public Speaking",
                "Teamwork"
            ],
            "Entrepreneurship Quality Control": [
                "Problem Solving",
                "Empathy",
                "Critical Thinking",
                "Financial Literacy"
            ],
            "Public Relations Development": [
                "Research",
                "Public Speaking",
                "Communication",
                "Financial Literacy"
            ],
            "Logistics Research": [
                "Negotiation",
                "Communication",
                "Market Analysis",
                "Strategic Planning"
            ],
            "Retail Consultancy": [
                "Financial Literacy",
                "Critical Thinking",
                "Teamwork",
                "Empathy"
            ],
            "Human Resources Support": [
                "Problem Solving",
                "Teamwork",
                "Critical Thinking",
                "Strategic Planning"
            ],
            "Venture Capital Support": [
                "Negotiation",
                "Empathy",
                "Problem Solving",
                "Teamwork"
            ],
            "Retail Policy": [
                "Critical Thinking",
                "Market Analysis",
                "Empathy",
                "Leadership"
            ],
            "Banking Strategy": [
                "Leadership",
                "Teamwork",
                "Research",
                "Strategic Planning"
            ],
            "Actuarial Consultancy": [
                "Empathy",
                "Negotiation",
                "Financial Literacy",
                "Communication"
            ],
            "Finance Consultancy": [
                "Strategic Planning",
                "Research",
                "Teamwork",
                "Problem Solving"
            ],
            "Agribusiness Planning": [
                "Empathy",
                "Leadership",
                "Negotiation",
                "Strategic Planning"
            ],
            "Finance Systems": [
                "Communication",
                "Public Speaking",
                "Financial Literacy",
                "Leadership"
            ],
            "Real Estate Support": [
                "Strategic Planning",
                "Financial Literacy",
                "Teamwork",
                "Communication"
            ],
            "Entrepreneurship Technology": [
                "Problem Solving",
                "Negotiation",
                "Empathy",
                "Teamwork"
            ],
            "Corporate Development": [
                "Research",
                "Financial Literacy",
                "Empathy",
                "Problem Solving"
            ],
            "Venture Capital Strategy": [
                "Teamwork",
                "Problem Solving",
                "Risk Assessment",
                "Public Speaking"
            ],
            "Marketing Ethics": [
                "Market Analysis",
                "Teamwork",
                "Strategic Planning",
                "Negotiation"
            ],
            "Real Estate Ethics": [
                "Strategic Planning",
                "Financial Literacy",
                "Empathy",
                "Teamwork"
            ],
            "Accounting Consultancy": [
                "Financial Literacy",
                "Public Speaking",
                "Strategic Planning",
                "Problem Solving"
            ],
            "Public Relations Sales": [
                "Teamwork",
                "Strategic Planning",
                "Financial Literacy",
                "Communication"
            ],
            "Accounting Innovation": [
                "Empathy",
                "Public Speaking",
                "Financial Literacy",
                "Teamwork"
            ],
            "Human Resources Design": [
                "Negotiation",
                "Public Speaking",
                "Strategic Planning",
                "Leadership"
            ],
            "Agribusiness Management": [
                "Market Analysis",
                "Critical Thinking",
                "Communication",
                "Public Speaking"
            ],
            "Retail Management": [
                "Leadership",
                "Teamwork",
                "Negotiation",
                "Public Speaking"
            ],
            "Venture Capital Management": [
                "Problem Solving",
                "Research",
                "Leadership",
                "Teamwork"
            ],
            "Audit Policy": [
                "Leadership",
                "Market Analysis",
                "Problem Solving",
                "Communication"
            ],
            "Logistics Support": [
                "Critical Thinking",
                "Market Analysis",
                "Teamwork",
                "Strategic Planning"
            ],
            "Investment Development": [
                "Financial Literacy",
                "Strategic Planning",
                "Negotiation",
                "Problem Solving"
            ],
            "Actuarial Technology": [
                "Strategic Planning",
                "Leadership",
                "Problem Solving",
                "Empathy"
            ],
            "Taxation Innovation": [
                "Problem Solving",
                "Financial Literacy",
                "Critical Thinking",
                "Strategic Planning"
            ],
            "Business Support": [
                "Financial Literacy",
                "Teamwork",
                "Public Speaking",
                "Communication"
            ],
            "Entrepreneurship Sales": [
                "Research",
                "Market Analysis",
                "Empathy",
                "Risk Assessment"
            ],
            "Supply Chain Management": [
                "Problem Solving",
                "Market Analysis",
                "Critical Thinking",
                "Financial Literacy"
            ],
            "Trade Research": [
                "Empathy",
                "Negotiation",
                "Leadership",
                "Teamwork"
            ],
            "Agribusiness Innovation": [
                "Problem Solving",
                "Risk Assessment",
                "Critical Thinking",
                "Financial Literacy"
            ],
            "Hospitality Sales": [
                "Communication",
                "Risk Assessment",
                "Critical Thinking",
                "Empathy"
            ],
            "Banking Development": [
                "Communication",
                "Financial Literacy",
                "Problem Solving",
                "Market Analysis"
            ],
            "Investment Management": [
                "Critical Thinking",
                "Market Analysis",
                "Research",
                "Problem Solving"
            ],
            "Management Research": [
                "Research",
                "Problem Solving",
                "Financial Literacy",
                "Empathy"
            ],
            "Banking Innovation": [
                "Research",
                "Empathy",
                "Communication",
                "Critical Thinking"
            ],
            "Agribusiness Strategy": [
                "Public Speaking",
                "Communication",
                "Problem Solving",
                "Negotiation"
            ],
            "Public Relations Research": [
                "Problem Solving",
                "Leadership",
                "Strategic Planning",
                "Market Analysis"
            ],
            "Business Strategy": [
                "Risk Assessment",
                "Financial Literacy",
                "Market Analysis",
                "Communication"
            ],
            "Audit Planning": [
                "Negotiation",
                "Teamwork",
                "Research",
                "Risk Assessment"
            ],
            "Human Resources Operations": [
                "Research",
                "Market Analysis",
                "Teamwork",
                "Problem Solving"
            ],
            "Corporate Strategy": [
                "Risk Assessment",
                "Critical Thinking",
                "Negotiation",
                "Strategic Planning"
            ],
            "Accounting Administration": [
                "Market Analysis",
                "Problem Solving",
                "Leadership",
                "Critical Thinking"
            ],
            "Finance Ethics": [
                "Financial Literacy",
                "Negotiation",
                "Public Speaking",
                "Strategic Planning"
            ],
            "Supply Chain Ethics": [
                "Critical Thinking",
                "Risk Assessment",
                "Negotiation",
                "Strategic Planning"
            ],
            "Management Innovation": [
                "Research",
                "Negotiation",
                "Public Speaking",
                "Leadership"
            ],
            "Supply Chain Administration": [
                "Negotiation",
                "Empathy",
                "Teamwork",
                "Problem Solving"
            ],
            "Trade Technology": [
                "Empathy",
                "Negotiation",
                "Risk Assessment",
                "Leadership"
            ],
            "Hospitality Support": [
                "Leadership",
                "Risk Assessment",
                "Teamwork",
                "Negotiation"
            ],
            "Retail Development": [
                "Strategic Planning",
                "Research",
                "Problem Solving",
                "Market Analysis"
            ],
            "Logistics Policy": [
                "Critical Thinking",
                "Market Analysis",
                "Teamwork",
                "Problem Solving"
            ],
            "Banking Systems": [
                "Market Analysis",
                "Strategic Planning",
                "Leadership",
                "Problem Solving"
            ],
            "Insurance Management": [
                "Market Analysis",
                "Critical Thinking",
                "Research",
                "Public Speaking"
            ],
            "Business Quality Control": [
                "Problem Solving",
                "Research",
                "Risk Assessment",
                "Market Analysis"
            ],
            "Finance Education": [
                "Risk Assessment",
                "Market Analysis",
                "Leadership",
                "Empathy"
            ],
            "Agribusiness Operations": [
                "Market Analysis",
                "Communication",
                "Strategic Planning",
                "Critical Thinking"
            ],
            "Agribusiness Development": [
                "Public Speaking",
                "Market Analysis",
                "Teamwork",
                "Communication"
            ],
            "Corporate Planning": [
                "Financial Literacy",
                "Risk Assessment",
                "Teamwork",
                "Leadership"
            ],
            "Audit Systems": [
                "Market Analysis",
                "Critical Thinking",
                "Strategic Planning",
                "Financial Literacy"
            ],
            "Venture Capital Design": [
                "Strategic Planning",
                "Problem Solving",
                "Communication",
                "Research"
            ],
            "Hospitality Policy": [
                "Research",
                "Problem Solving",
                "Leadership",
                "Financial Literacy"
            ],
            "Banking Sales": [
                "Research",
                "Strategic Planning",
                "Public Speaking",
                "Negotiation"
            ],
            "Business Analysis": [
                "Risk Assessment",
                "Empathy",
                "Communication",
                "Strategic Planning"
            ],
            "Venture Capital Consultancy": [
                "Public Speaking",
                "Leadership",
                "Risk Assessment",
                "Market Analysis"
            ],
            "Venture Capital Innovation": [
                "Empathy",
                "Research",
                "Financial Literacy",
                "Teamwork"
            ],
            "Corporate Management": [
                "Risk Assessment",
                "Market Analysis",
                "Empathy",
                "Teamwork"
            ],
            "Agribusiness Administration": [
                "Research",
                "Critical Thinking",
                "Public Speaking",
                "Problem Solving"
            ],
            "Trade Quality Control": [
                "Leadership",
                "Negotiation",
                "Empathy",
                "Public Speaking"
            ],
            "Trade Design": [
                "Negotiation",
                "Critical Thinking",
                "Teamwork",
                "Problem Solving"
            ],
            "Business Operations": [
                "Leadership",
                "Risk Assessment",
                "Negotiation",
                "Critical Thinking"
            ],
            "Insurance Innovation": [
                "Problem Solving",
                "Market Analysis",
                "Financial Literacy",
                "Empathy"
            ],
            "Retail Research": [
                "Market Analysis",
                "Teamwork",
                "Public Speaking",
                "Negotiation"
            ],
            "Entrepreneurship Design": [
                "Strategic Planning",
                "Public Speaking",
                "Communication",
                "Research"
            ],
            "Logistics Strategy": [
                "Teamwork",
                "Strategic Planning",
                "Research",
                "Communication"
            ],
            "Venture Capital Planning": [
                "Public Speaking",
                "Communication",
                "Strategic Planning",
                "Negotiation"
            ],
            "Supply Chain Policy": [
                "Problem Solving",
                "Leadership",
                "Teamwork",
                "Communication"
            ],
            "Venture Capital Quality Control": [
                "Teamwork",
                "Negotiation",
                "Strategic Planning",
                "Financial Literacy"
            ],
            "Supply Chain Development": [
                "Research",
                "Financial Literacy",
                "Empathy",
                "Leadership"
            ],
            "Hospitality Systems": [
                "Public Speaking",
                "Research",
                "Strategic Planning",
                "Communication"
            ],
            "Finance Innovation": [
                "Public Speaking",
                "Empathy",
                "Communication",
                "Leadership"
            ],
            "Trade Operations": [
                "Market Analysis",
                "Critical Thinking",
                "Teamwork",
                "Risk Assessment"
            ],
            "Venture Capital Operations": [
                "Leadership",
                "Financial Literacy",
                "Research",
                "Negotiation"
            ],
            "Finance Design": [
                "Public Speaking",
                "Empathy",
                "Communication",
                "Problem Solving"
            ],
            "E-commerce Administration": [
                "Strategic Planning",
                "Market Analysis",
                "Empathy",
                "Risk Assessment"
            ],
            "Public Relations Policy": [
                "Leadership",
                "Risk Assessment",
                "Problem Solving",
                "Teamwork"
            ],
            "Stock Market Innovation": [
                "Research",
                "Critical Thinking",
                "Problem Solving",
                "Financial Literacy"
            ],
            "Finance Technology": [
                "Strategic Planning",
                "Negotiation",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Audit Development": [
                "Communication",
                "Market Analysis",
                "Public Speaking",
                "Problem Solving"
            ],
            "Actuarial Planning": [
                "Negotiation",
                "Research",
                "Risk Assessment",
                "Strategic Planning"
            ],
            "Stock Market Analysis": [
                "Research",
                "Communication",
                "Teamwork",
                "Empathy"
            ],
            "Banking Management": [
                "Communication",
                "Strategic Planning",
                "Financial Literacy",
                "Teamwork"
            ],
            "Actuarial Development": [
                "Financial Literacy",
                "Risk Assessment",
                "Public Speaking",
                "Negotiation"
            ],
            "Trade Systems": [
                "Market Analysis",
                "Strategic Planning",
                "Communication",
                "Public Speaking"
            ],
            "Entrepreneurship Operations": [
                "Strategic Planning",
                "Problem Solving",
                "Risk Assessment",
                "Leadership"
            ],
            "Hospitality Ethics": [
                "Communication",
                "Risk Assessment",
                "Market Analysis",
                "Negotiation"
            ],
            "Taxation Technology": [
                "Empathy",
                "Problem Solving",
                "Teamwork",
                "Market Analysis"
            ],
            "Entrepreneurship Management": [
                "Negotiation",
                "Financial Literacy",
                "Teamwork",
                "Critical Thinking"
            ],
            "Audit Safety": [
                "Negotiation",
                "Communication",
                "Research",
                "Critical Thinking"
            ],
            "Management Planning": [
                "Critical Thinking",
                "Financial Literacy",
                "Problem Solving",
                "Risk Assessment"
            ],
            "Stock Market Education": [
                "Market Analysis",
                "Research",
                "Problem Solving",
                "Leadership"
            ],
            "Accounting Design": [
                "Critical Thinking",
                "Communication",
                "Research",
                "Empathy"
            ],
            "Actuarial Operations": [
                "Public Speaking",
                "Empathy",
                "Teamwork",
                "Leadership"
            ],
            "Marketing Strategy": [
                "Communication",
                "Empathy",
                "Market Analysis",
                "Negotiation"
            ],
            "Logistics Development": [
                "Teamwork",
                "Market Analysis",
                "Communication",
                "Research"
            ],
            "Management Quality Control": [
                "Leadership",
                "Financial Literacy",
                "Research",
                "Risk Assessment"
            ],
            "Business Consultancy": [
                "Risk Assessment",
                "Public Speaking",
                "Negotiation",
                "Communication"
            ],
            "Accounting Systems": [
                "Communication",
                "Problem Solving",
                "Strategic Planning",
                "Risk Assessment"
            ],
            "Supply Chain Strategy": [
                "Financial Literacy",
                "Negotiation",
                "Strategic Planning",
                "Problem Solving"
            ],
            "Management Technology": [
                "Critical Thinking",
                "Financial Literacy",
                "Problem Solving",
                "Negotiation"
            ],
            "Taxation Policy": [
                "Negotiation",
                "Empathy",
                "Critical Thinking",
                "Market Analysis"
            ],
            "Insurance Research": [
                "Problem Solving",
                "Public Speaking",
                "Strategic Planning",
                "Leadership"
            ],
            "Agribusiness Policy": [
                "Market Analysis",
                "Leadership",
                "Critical Thinking",
                "Teamwork"
            ],
            "Trade Support": [
                "Strategic Planning",
                "Problem Solving",
                "Market Analysis",
                "Leadership"
            ],
            "Business Planning": [
                "Public Speaking",
                "Critical Thinking",
                "Teamwork",
                "Research"
            ],
            "Audit Consultancy": [
                "Empathy",
                "Financial Literacy",
                "Leadership",
                "Research"
            ],
            "Management Operations": [
                "Negotiation",
                "Communication",
                "Risk Assessment",
                "Critical Thinking"
            ],
            "Economics Systems": [
                "Risk Assessment",
                "Leadership",
                "Teamwork",
                "Negotiation"
            ],
            "Business Technology": [
                "Risk Assessment",
                "Public Speaking",
                "Leadership",
                "Teamwork"
            ],
            "Economics Planning": [
                "Critical Thinking",
                "Leadership",
                "Empathy",
                "Strategic Planning"
            ],
            "Agribusiness Research": [
                "Financial Literacy",
                "Strategic Planning",
                "Negotiation",
                "Problem Solving"
            ],
            "Real Estate Analysis": [
                "Empathy",
                "Problem Solving",
                "Communication",
                "Strategic Planning"
            ],
            "Business Administration": [
                "Market Analysis",
                "Negotiation",
                "Leadership",
                "Communication"
            ],
            "Public Relations Systems": [
                "Communication",
                "Critical Thinking",
                "Market Analysis",
                "Teamwork"
            ],
            "Marketing Support": [
                "Leadership",
                "Market Analysis",
                "Risk Assessment",
                "Negotiation"
            ],
            "Trade Education": [
                "Public Speaking",
                "Communication",
                "Strategic Planning",
                "Problem Solving"
            ],
            "Hospitality Design": [
                "Leadership",
                "Risk Assessment",
                "Empathy",
                "Teamwork"
            ],
            "Business Ethics": [
                "Problem Solving",
                "Negotiation",
                "Empathy",
                "Critical Thinking"
            ],
            "Public Relations Management": [
                "Critical Thinking",
                "Negotiation",
                "Communication",
                "Public Speaking"
            ],
            "Marketing Management": [
                "Leadership",
                "Research",
                "Negotiation",
                "Teamwork"
            ],
            "Insurance Policy": [
                "Problem Solving",
                "Negotiation",
                "Teamwork",
                "Public Speaking"
            ],
            "Marketing Research": [
                "Leadership",
                "Market Analysis",
                "Negotiation",
                "Empathy"
            ],
            "E-commerce Analysis": [
                "Communication",
                "Public Speaking",
                "Negotiation",
                "Strategic Planning"
            ],
            "Insurance Planning": [
                "Risk Assessment",
                "Critical Thinking",
                "Research",
                "Empathy"
            ],
            "Accounting Strategy": [
                "Empathy",
                "Strategic Planning",
                "Market Analysis",
                "Leadership"
            ],
            "Human Resources Planning": [
                "Market Analysis",
                "Research",
                "Risk Assessment",
                "Critical Thinking"
            ],
            "Stock Market Systems": [
                "Problem Solving",
                "Market Analysis",
                "Teamwork",
                "Negotiation"
            ],
            "Trade Planning": [
                "Risk Assessment",
                "Communication",
                "Financial Literacy",
                "Problem Solving"
            ],
            "Actuarial Support": [
                "Critical Thinking",
                "Strategic Planning",
                "Risk Assessment",
                "Public Speaking"
            ],
            "Taxation Planning": [
                "Communication",
                "Public Speaking",
                "Market Analysis",
                "Empathy"
            ],
            "Real Estate Technology": [
                "Market Analysis",
                "Problem Solving",
                "Teamwork",
                "Communication"
            ],
            "Agribusiness Support": [
                "Communication",
                "Negotiation",
                "Empathy",
                "Teamwork"
            ],
            "Public Relations Support": [
                "Negotiation",
                "Teamwork",
                "Critical Thinking",
                "Strategic Planning"
            ],
            "Actuarial Analysis": [
                "Negotiation",
                "Empathy",
                "Risk Assessment",
                "Public Speaking"
            ],
            "Entrepreneurship Development": [
                "Teamwork",
                "Strategic Planning",
                "Communication",
                "Risk Assessment"
            ],
            "Marketing Sales": [
                "Financial Literacy",
                "Public Speaking",
                "Teamwork",
                "Empathy"
            ],
            "Marketing Development": [
                "Public Speaking",
                "Empathy",
                "Leadership",
                "Research"
            ],
            "Venture Capital Policy": [
                "Teamwork",
                "Strategic Planning",
                "Risk Assessment",
                "Financial Literacy"
            ],
            "Economics Research": [
                "Financial Literacy",
                "Teamwork",
                "Leadership",
                "Public Speaking"
            ],
            "Insurance Ethics": [
                "Teamwork",
                "Research",
                "Negotiation",
                "Market Analysis"
            ],
            "Investment Analysis": [
                "Strategic Planning",
                "Leadership",
                "Research",
                "Problem Solving"
            ],
            "Real Estate Management": [
                "Leadership",
                "Teamwork",
                "Public Speaking",
                "Research"
            ],
            "Retail Technology": [
                "Communication",
                "Strategic Planning",
                "Leadership",
                "Negotiation"
            ],
            "Supply Chain Operations": [
                "Risk Assessment",
                "Market Analysis",
                "Problem Solving",
                "Financial Literacy"
            ],
            "Finance Policy": [
                "Problem Solving",
                "Negotiation",
                "Strategic Planning",
                "Communication"
            ]
        }
    }
}

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("dataset.csv")
    # Parse Skill Levels JSON
    df["Skill Levels"] = df["Skill Levels"].apply(json.loads)
    return df

df = load_data()

# UI Styling
st.title("🚀 Career Recommender System")
st.markdown("Find your ideal career path based on your stream, interests, and skills.")

# Sidebar for inputs
st.sidebar.header("User Input")

# 1. Stream Selection
stream = st.sidebar.selectbox("Select your Stream", ["Science", "Arts", "Commerce"])

# 2. Interest Selection (Stream-specific) - Up to 5 interests
interests = taxonomy[stream]["interests"]
selected_interests = st.sidebar.multiselect(
    f"Select your Interests in {stream} (up to 5)",
    sorted(interests),
    max_selections=5,
    help="You can select up to 5 interests to get personalized career recommendations."
)

if not selected_interests:
    st.sidebar.warning("Please select at least one interest to proceed.")
    st.stop()

# 3. Skill Selection (Interest-specific) - Aggregate skills from all selected interests
# Collect all unique skills from selected interests
all_relevant_skills = set()
for interest in selected_interests:
    skills = taxonomy[stream]["interest_skills"].get(interest, ["Communication", "Problem Solving", "Critical Thinking"])
    all_relevant_skills.update(skills)

relevant_skills = sorted(list(all_relevant_skills))

st.sidebar.subheader(f"Rate your Skills for {', '.join(selected_interests)} (0-5)")

# Display skill scale explanation
with st.sidebar.expander("📊 Skill Scale Explanation"):
    st.markdown("""
    **0 - No Experience:** Never worked with this skill
    
    **1 - Beginner:** Basic understanding, minimal practical experience
    
    **2 - Elementary:** Can perform simple tasks with guidance
    
    **3 - Intermediate:** Can work independently on routine tasks
    
    **4 - Advanced:** Expert-level skills, can handle complex tasks
    
    **5 - Master:** Exceptional expertise, can teach and lead others
    """)

user_skills = {}
for skill in relevant_skills:
    user_skills[skill] = st.sidebar.slider(f"{skill}", 0, 5, 2, help="Rate your proficiency level (0-5)")

# Recommendation Logic
def calculate_compatibility(user_skills, career_skills):
    total_score = 0
    max_score = 0
    skill_gaps = {}
    
    for skill, required_level in career_skills.items():
        user_level = user_skills.get(skill, 0)
        # Compatibility for this skill: (user_level / required_level) capped at 1.0
        # Handle case where required_level is 0 to avoid division by zero
        if required_level == 0:
            skill_score = 1.0 if user_level == 0 else 1.0
        else:
            skill_score = min(user_level / required_level, 1.0)
        total_score += skill_score
        max_score += 1
        
        gap = max(0, required_level - user_level)
        skill_gaps[skill] = gap
        
    compatibility = (total_score / max_score) * 100 if max_score > 0 else 0
    return round(compatibility, 2), skill_gaps

if st.sidebar.button("Recommend Careers"):
    # Filter careers by stream and any of the selected interests
    filtered_df = df[(df["Stream Eligibility"] == stream) & (df["Interest Domain Mapping"].isin(selected_interests))]
    
    results = []
    for _, row in filtered_df.iterrows():
        comp, gaps = calculate_compatibility(user_skills, row["Skill Levels"])
        results.append({
            "Career Name": row["Career Name"],
            "Sector": row["Sector / Industry"],
            "Compatibility": comp,
            "Gaps": gaps,
            "Required Skills": row["Required Skills"],
            "Required Levels": row["Skill Levels"],
            "Growth": row["Career Growth Outlook"],
            "Salary": row["Average Salary Range in India"],
            "Education": row["Required Education"],
            "Pathway": row["Education Pathway"]
        })
    
    # Sort by compatibility
    results = sorted(results, key=lambda x: x["Compatibility"], reverse=True)
    
    # Display Top 10
    interests_str = ", ".join(selected_interests)
    st.subheader(f"Top Career Recommendations for {interests_str}")
    
    if not results:
        st.warning("No careers found matching your criteria. Try adjusting your interest or skills.")
    else:
        for i, res in enumerate(results[:10]):
            with st.expander(f"{i+1}. {res['Career Name']} - {res['Compatibility']}% Match"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Sector:** {res['Sector']}")
                    st.write(f"**Growth Outlook:** {res['Growth']}")
                    st.write(f"**Average Salary:** {res['Salary']}")
                    st.write(f"**Required Education:** {res['Education']}")
                
                with col2:
                    st.write("**Skill Gap Analysis:**")
                    for skill, gap in res['Gaps'].items():
                        req = res['Required Levels'][skill]
                        user = user_skills.get(skill, 0)
                        color = "green" if gap == 0 else "orange" if gap <= 1 else "red"
                        st.markdown(f"- {skill}: Required {req}, You {user} (Gap: :{color}[{gap}])")
                
                st.info(f"**Education Pathway:** {res['Pathway']}")

else:
    st.info("Please select your stream, interests (up to 5), and rate your skills in the sidebar, then click 'Recommend Careers'.")

# Footer
st.markdown("---")
st.caption("Career Recommender System - Powered by National Occupational Standards Data")
