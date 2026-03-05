title: THE EDINBURGH ESCAPE TEST
tools: [Excel]
context_title: A little more <span>context</span>
dashboard_image: Projects/AirBnB.png
summary: Finding a place to stay in Edinburgh is harder than finding water on Mars. The goal was to dissect the local Airbnb market to see if I could find a "hidden gem" or if I’m destined to sleep on a park bench near the Royal Mile.
tabs:
  - name: Dataset
    content: |
       <p>There are total of <span class="text-highlight">52 fields</span> in the original dataset, which can be categoried into <span class="text-highlight">7 tables</span>:</p>
       <ul>
          <li>Host about</li>
          <li>House description</li>
          <li>House facilities</li>
          <li>House availability</li>
          <li>Price</li>
          <li>Review</li>
          <li>Renting policy</li>
       </ul>
    content_col2: |
        <img src="{{ url_for('static', filename='Projects/AirBnB.png') }}" alt="AirBnB" style="width:100%; height:100%; object-fit: contain;">
  - name: Findings
    content: |
      <p>The analysis of <span class="text-highlight">10,289 rooms</span> reveals a market heavily dominated by <span class="text-highlight">"Entire Home/Apt"</span> listings, indicating a mature short-term rental ecosystem.</p>
      <p>Established an average market rate of <span class="text-highlight">$109.86</span>. Price distribution analysis shows a significant concentration of listings in the <span class="text-highlight">sub-$200 range</span>, despite high-end outliers.</p>
    content_col2: |
      <p>An average rating of <span class="text-highlight">94.95%</span> suggests a <span class="text-highlight">hyper-competitive</span> environment. With the distribution heavily skewed toward the 90-100% bracket, a high rating is a baseline requirement rather than a premium feature.</p>
  - name: Tools
    content: |
        <ul>
        <li><span class="text-highlight">Power Query</span>: Built a simple yet robust pipeline to automate the extraction and transformation of <span class="text-highlight">10,000+ messy records</span> into a clean, analysis-ready schema</li>
        <li><span class="text-highlight">Power Pivot</span>: Engineered a data model using <span class="text-highlight">DAX</span> to calculate dynamic KPIs and enable high-speed cross-filtering.</li>
        </ul>
    content_col2: |
        <ul>
        <li><span class="text-highlight">Pivot Table</span>: Leveraged PivotChart to design an <span class="text-highlight">interactive dashboard</span> focusing on UX/UI principles to allow stakeholders to drill down from city-wide trends to specific room details.</li>
        <li><span class="text-highlight">VBA Macros</span>: Integrated VBA and advanced Excel functions to build a <span class="text-highlight">high-speed retrieval system</span>, allowing users to instantly extract granular room details by ID. </li>
        </ul>

  - name: Method
    content: |
      <p><span class="text-highlight">Data cleaning</span> process</p>
      <ul>
          <li>Standardized <span class="text-highlight">heterogeneous field formats</span></li>
          <li>Implemented <span class="text-highlight">text-cleaning logic</span> to rectify spelling inconsistencies and noise within descriptive listing fields.</li>
      </ul>

    content_col2: |
      <p><span class="text-highlight">Descriptive Modeling</span></p>
      <ul>
          <li>Utilized <span class="text-highlight">frequency distribution analysis</span> to map Price and Rating variances, providing a comprehensive <span class="text-highlight">360-degree overview</span> of market volatility and guest expectations.</li>
      </ul>