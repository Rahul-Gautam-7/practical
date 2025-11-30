Task Overview 
Create a custom Odoo 18 module that extends the Sales module with deadline & priority 
logic, validations, computed fields, cron automation, and security rules. 
Module Name 
sale_enhancement 
Requirements 
1. Model Enhancements 
A. Add the following fields to sale.order: - delivery_deadline (Date) - priority_level (Selection: low, medium, high) – Default: medium - is_deadline_overdue (Boolean, computed) - deadline_delay_days (Integer, computed) - customer_rating (Float, default=0.0)
--------------------------------------------------------- 
2. Compute Logic 
A. is_deadline_overdue: - True if today > delivery_deadline 
is_deadline_overdue should be true if today’s date is more than the delivery_deadline.  
There should be one cron run every day for this computation. 
B. deadline_delay_days: - Compute difference in days if overdue, else 0 
C. On select partner_id: - Add one field in res.partner customer_rating (Integer). When a customer is selected in sale 
order, copy customer_rating from customer to sale order.
 --------------------------------------------------------- 
3. Validations 
A. User cannot confirm order if delivery_deadline is not set   
Error: “Please set a Delivery Deadline before confirming the order.” 
B. If priority_level = 'high': - delivery_deadline must be within 3 days of order date 
C. customer_rating must be between 0 and 5
 --------------------------------------------------------- 
4. Views (XML) 
A. Create tab “Extra Info” and add: - delivery_deadline - priority_level - customer_rating - is_deadline_overdue (readonly) - deadline_delay_days (readonly) 
B. Tree View Decorations: - Red: overdue - Yellow: high priority - Green: low priority
 --------------------------------------------------------- 
5. Security Rules 
Create groups: - Sales Manager: full rights - Sales User: read-only for deadline & priority
 ---------------------------------------------------------
 6. Server Action 
Create one server action that can be used in form or list view in sales orders: “Mark 
Deadline Extended by 3 Days” - Adds 3 days to delivery_deadline - Logs chatter message: “Deadline extended by 3 days.” 
----------------------------------------------------------
7. Portal 
In portal, sale order list view should have a filter based on the Priority (High,  Medium, Low) 
and Overdue (show orders whose deadline is already passed and still not confirmed) 
