title: CROMA RETAIL ANALYSIS
tools: [Python, Tableau]
context_title: A little more <span>context</span>
dashboard_image: Projects/Croma.png
summary: Understanding the pulse of consumer electronics. I analyzed thousands of data points to uncover pricing strategies and performance metrics for Home Appliance products.
tabs:
  - name: Dataset
    content: |
       <p><span class="text-highlight">Raw data</span> was scraped from the Croma website to collect information related to Home Appliance products.</p>
       <p>The data was then parsed to extract <span class="text-highlight">more detailed insights</span>.</p>
       <p>Specifically, the original scraped data contained <span class="text-highlight">7 fields</span>: Category, Title, Price, Discount, Rating, Reviews, and Delivery.</p>
       <p>After feature extraction, the dataset was expanded to <span class="text-highlight">19 fields</span>.</p>
    content_col2: |
        <img src="{{ url_for('static', filename='Projects/Croma.png') }}" alt="Croma" style="width:100%; height:100%; object-fit: contain;">
  - name: Findings
    content: |
      <p><span class="text-highlight">Discount Impact</span>: Found that higher discount percentages don't always correlate with higher ratings.</p>
      <p><span class="text-highlight">Brand Performance</span>: Identified top-performing brands in the <span class="text-highlight">Home Appliance</span> segment based on customer reviews.</p>
    content_col2: |
      <p><span class="text-highlight">Price Skewness</span>: Most products are concentrated in the <span class="text-highlight">mid-price range</span>, with few luxury outliers.</p>
  - name: Tools
    content: |
        <ul>
        <li><span class="text-highlight">Python (Pandas)</span>: Used for sophisticated data manipulation and <span class="text-highlight">feature engineering</span>.</li>
        <li><span class="text-highlight">Tableau</span>: Visualized the retail landscape to identify <span class="text-highlight">market gaps</span>.</li>
        </ul>
    content_col2: |
        <ul>
        <li><span class="text-highlight">Web Scraping</span>: Automated the collection of competitive intelligence data.</li>
        </ul>
  - name: Method
    content: |
      <p><span class="text-highlight">Feature Extraction</span></p>
      <ul>
          <li>Derived new metrics like <span class="text-highlight">price per rating point</span> to measure value.</li>
      </ul>
    content_col2: |
      <p><span class="text-highlight">Data Validation</span></p>
      <ul>
          <li>Implemented <span class="text-highlight">cross-checking</span> between scraped data and official brand price lists.</li>
      </ul>