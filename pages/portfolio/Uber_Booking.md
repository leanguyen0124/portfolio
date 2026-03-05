title: THE URBAN FLOW — UBER BOOKING ANALYSIS
tools: [Excel, Tableau]
context_title: A little more <span>context</span>
dashboard_image: Projects/Uber.png
summary: Mapping the chaotic movement of a digital metropolis. From 93,000 successful trips to the black holes of driver cancellations, I tracked the signals that keep the city moving.
tabs:
  - name: Dataset
    content: |
       <p>Total of <span class="text-highlight">20 fields</span> in the original dataset recording <span class="text-highlight">93,000 successful Uber bookings</span> in 2024.</p>
       <p>Includes <span class="text-highlight">Booking ID</span>, <span class="text-highlight">Ride Type</span>, <span class="text-highlight">Status</span>, and <span class="text-highlight">Cancellation Reasons</span>.</p>
    content_col2: |
        <img src="{{ url_for('static', filename='Projects/Uber.png') }}" alt="Uber" style="width:100%; height:100%; object-fit: contain;">
  - name: Findings
    content: |
      <p><span class="text-highlight">Booking Success Rate</span>: Analyzed the ratio of completed trips vs. cancellations.</p>
      <p><span class="text-highlight">Cancellation Drivers</span>: Identified <span class="text-highlight">"Driver not reaching on time"</span> as the primary cause for customer-initiated cancellations.</p>
    content_col2: |
      <p><span class="text-highlight">Peak Demand</span>: Found significant spikes in booking requests during <span class="text-highlight">late evening hours</span> across major urban sectors.</p>
  - name: Tools
    content: |
        <ul>
        <li><span class="text-highlight">Excel</span>: Performed initial data cleaning and <span class="text-highlight">exploratory data analysis (EDA)</span>.</li>
        <li><span class="text-highlight">Tableau</span>: Created a comprehensive dashboard to monitor <span class="text-highlight">real-time booking trends</span>.</li>
        </ul>
    content_col2: |
        <ul>
        <li><span class="text-highlight">Statistical Modeling</span>: Used to predict cancellation likelihood based on ride type and time.</li>
        </ul>
  - name: Method
    content: |
      <p><span class="text-highlight">Data Normalization</span></p>
      <ul>
          <li>Cleaned <span class="text-highlight">missing values</span> and standardized ride status categories.</li>
      </ul>
    content_col2: |
      <p><span class="text-highlight">Trend Analysis</span></p>
      <ul>
          <li>Applied <span class="text-highlight">moving averages</span> to smooth out booking volatility and identify clear urban flow patterns.</li>
      </ul>