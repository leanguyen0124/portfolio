title: SAMSUNG PRICE ANALYSIS
tools: [Tableau, SQL, Python]
context_title: A little more <span>context</span>
dashboard_image: Projects/Price_analys.png
summary: Tracking the shifting costs of tech across the galaxy. I mapped the pricing strategies of major retail giants to see who is extracting the most value from the user base and where the 'discount black holes' actually exist.
tabs:
  - name: Dataset
    content: |
       <p>The raw dataset was scraped from <span class="text-highlight">Samsung.vn</span>, <span class="text-highlight">Thegioididong.vn</span>, <span class="text-highlight">Samcenter.vn</span>, and <span class="text-highlight">Viettel Store</span>.</p>
       <p>Contains pricing information for <span class="text-highlight">smartphone and tablet</span> product lines.</p>
    content_col2: |
        <img src="{{ url_for('static', filename='Projects/Price_analys.png') }}" alt="Samsung" style="width:100%; height:100%; object-fit: contain;">
  - name: Findings
    content: |
      <p><span class="text-highlight">Retailer Comparison</span>: Identified significant price variances across different platforms for identical models.</p>
      <p><span class="text-highlight">Discount Patterns</span>: Discovered that certain retailers offer much deeper discounts on <span class="text-highlight">high-end models</span> compared to mid-range ones.</p>
    content_col2: |
      <p><span class="text-highlight">RAM vs Price</span>: Established a strong correlation between RAM capacity and price premiums, identifying the <span class="text-highlight">best value-for-money</span> configurations.</p>
  - name: Tools
    content: |
        <ul>
        <li><span class="text-highlight">Python (BeautifulSoup)</span>: Developed custom scrapers to collect real-time pricing data.</li>
        <li><span class="text-highlight">SQL Server</span>: Used for data cleaning, <span class="text-highlight">normalization</span>, and storing structured tech specifications.</li>
        </ul>
    content_col2: |
        <ul>
        <li><span class="text-highlight">Tableau</span>: Built an interactive dashboard to visualize <span class="text-highlight">price distribution</span> and competitive landscapes.</li>
        </ul>
  - name: Method
    content: |
      <p><span class="text-highlight">Web Scraping & ETL</span></p>
      <ul>
          <li>Automated data extraction from 4 major e-commerce sites.</li>
          <li>Implemented <span class="text-highlight">matching logic</span> to link identical products across different retailers.</li>
      </ul>
    content_col2: |
      <p><span class="text-highlight">Comparative Analysis</span></p>
      <ul>
          <li>Calculated <span class="text-highlight">Net Cash Value</span> after promotions to provide a true "apples-to-apples" price comparison.</li>
      </ul>