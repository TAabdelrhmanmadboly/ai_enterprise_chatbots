"""Schema summary for SQL generation."""

SCHEMA = """
SQLite tables: Customers(CustomerId,CustomerCode,CustomerName,Email,Phone,IsActive), Vendors(VendorId,VendorCode,VendorName,IsActive), Sites(SiteId,SiteCode,SiteName,IsActive), Locations(LocationId,SiteId,LocationCode,LocationName,IsActive), Items(ItemId,ItemCode,ItemName,Category,IsActive), Assets(AssetId,AssetTag,AssetName,SiteId,LocationId,Status,Cost,VendorId), Bills(BillId,VendorId,BillNumber,BillDate,TotalAmount,Status), PurchaseOrders(POId,PONumber,VendorId,PODate,Status,SiteId), PurchaseOrderLines(POLineId,POId,ItemId,Quantity,UnitPrice), SalesOrders(SOId,SONumber,CustomerId,SODate,Status,SiteId), SalesOrderLines(SOLineId,SOId,ItemId,Quantity,UnitPrice), AssetTransactions(AssetTxnId,AssetId,TxnType,TxnDate).
Rules: SELECT only. Use IsActive=1 where column exists. For Assets use Status != 'Disposed'.
"""
