# CS-340
A full-stack, interactive web dashboard built with Python, Dash, and MongoDB to filter and visualize animal shelter data. Developed for CS-340.



Grazioso Salvare Rescue Dashboard
An interactive data visualization tool engineered to query and analyze flexible, unstructured database records.

Frontend: Python, Dash, Plotly, Dash-Leaflet (UI components and interactive mapping)

Backend: MongoDB, PyMongo (NoSQL document storage and custom CRUD operations)

Data Manipulation: Pandas (dynamic data cleaning and aggregation)


Project Two Reflection
How do you write programs that are maintainable, readable, and adaptable?
Writing programs that are maintainable, readable, and adaptable requires strict adherence to established design patterns and a well-organized development environment. Utilizing PyCharm as my primary IDE for the custom CRUD Python module allowed for rigorous testing, clean formatting, and easier debugging. By implementing a Model-View-Controller (MVC) architecture, I ensured that the data handling (the MongoDB and Python Model) was cleanly isolated from the user interface (the Dash framework View and Controller).

The primary advantage of this modular approach is that the CRUD module acts as a completely independent bridge to the database. If Grazioso Salvare ever decides to migrate away from Dash to a different frontend framework, or if the database schema evolves, the CRUD module can be updated independently without breaking the entire application. In the future, this Python CRUD module can easily be repurposed for other web applications or data-driven projects that require a seamless, reusable connection to a NoSQL backend.

How do you approach a problem as a computer scientist?
As a computer scientist, I approach problems by first understanding the structure of the data and the end goal of the user. For Grazioso Salvare, the challenge was taking thousands of unstructured, flexible records from the Austin Animal Center and making them instantly actionable. I chose MongoDB specifically because its document-oriented nature handles flexible data beautifully, translating BSON directly into Python dictionaries for efficient manipulation.

This project differed from previous assignments because it required anticipating and solving user experience issues dynamically, rather than just writing static scripts. For example, when rendering the breed distribution pie chart in its unfiltered state, the sheer volume of unique breeds created a massive, overlapping block of unreadable text. To solve this, I engineered a solution using the pandas library within the callback function to dynamically isolate the top ten breeds and group the rest into an "Other" category. In the future, I will continue to apply this strategy of cleaning and aggregating data before rendering it to the client to ensure scalable and readable applications.

What do computer scientists do, and why does it matter?
Computer scientists design systems that transform raw, overwhelming data into clear, actionable insights. We build the architecture that allows users to interact with complex databases without needing to understand the underlying code.

This work matters because it directly impacts the efficiency and success of an organization's mission. For a company like Grazioso Salvare, manually searching through thousands of shelter records to find candidates for Water Rescue, Mountain/Wilderness Rescue, or Disaster Tracking would be incredibly time-consuming. By providing an interactive dashboard that automatically filters and maps suitable dogs based on specific parameters, this software drastically reduces their administrative burden, allowing them to focus on their primary goal: training rescue animals and saving lives.
