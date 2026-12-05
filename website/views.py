from django.shortcuts import render


def home(request):
    context = {
        "company_name": "Cadpoint",
        "branch1": "NEYYATTINKARA",
        "branch2": "TRIVANDRUM",
        "branch3": "MARTHANDAM",
        "address": "Second Floor, Vinayaka Tower, Above Fotonik Studio, SS Kovil Rd, Thampanoor, Thiruvananthapuram, Keralam 695001",
        "phone": "+91 9995386700", 
        "landline":"0471-4017603",
        "enquiry_url": "https://docs.google.com/forms/d/e/1FAIpQLSc99uyTKPWiLei7FUjbU3BC1N2smwTN3k6d_NXK-iArtwakuQ/viewform?usp=publish-editor",
        "intro": """
Edifice Technologies is an innovative and leading CAD/IT training institute that was established on 12th September 2018 in Marthandam, starting with just five students.

Today, our organization has grown significantly, having trained more than 2,000 + students in CAD and IT. We have expanded our presence with branches in Marthandam, Trivandrum, and Neyyattinkara.

We are affiliated with CADPOINT and STED Council ATC to offer certified courses. We provide quality CAD training, IT training, academic projects, internships, and placement assistance.

Our dedicated team of experienced CAD/IT professionals is committed to delivering quality education and practical learning experiences to help students develop the skills needed to succeed in their careers.
""",
        "services": [
            {
                
                "name": "CAD",
                "description": "Computer-Aided Design (CAD) is an essential technology used across all engineering disciplines to create, modify, and visualize accurate 2D drawings and 3D models. It improves design precision, productivity, and efficiency while simplifying planning, analysis, and documentation.",
            },
            {
                
                "name": "AI / ML",
                "description": "Artificial Intelligence (AI) & Machine Learning (ML) is the field of technology that enables computers and machines to perform tasks that typically require human intelligence. It combines data, algorithms, automation, and advanced computing techniques to help machines learn from experience, recognize patterns, make decisions, and solve complex problems. AI and ML are widely used in healthcare, education, business, robotics, and many other industries to improve efficiency, accuracy, and innovation.",
            },
            {
                "name": "PYTHON FULLSTACK",
                "description": "Python Full Stack Development is the process of designing, developing, and maintaining complete web applications using Python and related technologies. It combines frontend development, backend programming, database management, and API integration to create dynamic, responsive, and user-friendly websites and applications. Technologies such as HTML, CSS, JavaScript, Python, Django, Flask, and SQL are used to build, manage, and deliver efficient web solutions.",
            },
            {
                
                "name": "INTERIOR DESIGN",
                "description": "Interior designing is the art and science of enhancing indoor spaces to create functional, comfortable, and aesthetically pleasing environments. It combines creativity, space planning, colours, lighting, furniture, and materials to improve the overall appearance and usability of a space.",
            },
            {
               
                "name": "PRODUCT DESIGN",
                "description": "Product Design focuses on creating and developing mechanical components and assemblies using industry-standard CAD software such as SolidWorks, CATIA V5 and Siemens NX. Students learn 2D sketching, 3D modelling, surface design, assembly modelling and engineering drawing techniques used in real-world product development.",
            },
            {
               
                "name": "BIM",
                "description": "Building Information Modelling (BIM) is a smart digital process used to create and manage 3D building models with detailed architectural, structural, and MEP information. It improves design accuracy, coordination, collaboration, and efficiency throughout the entire building lifecycle.",
            },
        ],
        "certifications": [
            {
                "name": "Certificate 1",
                "detail": "Institutional certificate",
                "image": "images/certificate1.jpg",
            },
            {
                "name": "Certificate 2",
                "detail": "Training recognition",
                "image": "images/certificate2.jpg",
            },
            {
                "name": "Certificate 3",
                "detail": "Professional certificate",
                "image": "images/certificate3.jpg",
            },
            {
                "name": "Certificate 4",
                "detail": "Course recognition",
                "image": "images/certificate4.jpg",
            },
            {
                "name": "Certificate 5",
                "detail": "Institutional recognition",
                "image": "images/certificate5.jpg",
            },
            {
                "name": "Certificate 6",
                "detail": "Training certificate",
                "image": "images/certificate6.jpg",
            },
        ],
        "content_cards": [
            {
                "number": "01",
                "title": "Projects",
                "description": "Client Project",
                "image": "images/house2.jpeg",
            },
            {
                "number": "02",
                "title": "Events",
                "description": "SkillPro cash price winners",
                "image": "images/events.jpeg",
            },
            {
                "number": "03",
                "title": "Updates",
                "description": "SkillPro 2k27 ",
                "image": "images/browser.jpeg",
            },
        ],
    }
    return render(request, "website/home.html", context)
