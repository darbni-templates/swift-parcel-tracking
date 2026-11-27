-- Demo data: four hubs and six parcels, one in every stage. Times are UTC.
INSERT INTO hubs (id, name) VALUES
    (1, 'Sitra Hub'),
    (2, 'Manama Central'),
    (3, 'Muharraq Depot'),
    (4, 'Riffa Depot');

INSERT INTO parcels
    (id, tracking_no, shop, recipient, phone, address, kg, km, status, delivery_date, created_at,
     delivered_at)
VALUES
    (1, 'SP100001', 'Gulf Gadgets', 'Fatima Hasan', '33001122',
     'Flat 12, Building 455, Road 3803, Block 338, Adliya', 1.2, 8.5, 'delivered', '2026-11-23',
     '2026-11-22 05:10', '2026-11-23 13:40'),
    (2, 'SP100002', 'Dana Books', 'Ali Redha', '36114455',
     'House 87, Road 2410, Block 924, Riffa', 0.6, 14, 'out_for_delivery', '2026-11-24',
     '2026-11-23 06:20', NULL),
    (3, 'SP100003', 'Pearl Pets', 'Noor Khalil', '39556677',
     'Flat 3, Building 1021, Road 4630, Block 346, Juffair', 9.5, 6, 'at_hub', '2026-11-25',
     '2026-11-23 18:05', NULL),
    (4, 'SP100004', 'Seef Sneakers', 'Yousif Ahmed', '34228899',
     'Villa 9, Road 59, Block 259, Muharraq', 1.8, 11, 'created', '2026-11-25',
     '2026-11-24 05:30', NULL),
    (5, 'SP100005', 'Oud House', 'Mariam Saleh', '35990011',
     'Flat 21, Building 2244, Road 2832, Block 428, Seef', 2.4, 9, 'failed', '2026-11-23',
     '2026-11-21 07:00', NULL),
    (6, 'SP100006', 'Manama Mobiles', 'Huda Jaber', '37663300',
     'House 140, Road 1514, Block 115, Hidd', 0.4, 21, 'returned', '2026-11-19',
     '2026-11-17 09:45', NULL);

INSERT INTO events (parcel_id, status, hub_id, driver, note, at) VALUES
    (1, 'created', NULL, NULL, '', '2026-11-22 05:10'),
    (1, 'picked_up', NULL, NULL, '', '2026-11-22 09:30'),
    (1, 'at_hub', 1, NULL, '', '2026-11-22 15:05'),
    (1, 'out_for_delivery', 1, 'Hamad Isa', '', '2026-11-23 05:15'),
    (1, 'delivered', NULL, NULL, 'Left with the building guard', '2026-11-23 13:40'),
    (2, 'created', NULL, NULL, '', '2026-11-23 06:20'),
    (2, 'picked_up', NULL, NULL, '', '2026-11-23 10:00'),
    (2, 'at_hub', 2, NULL, '', '2026-11-23 16:45'),
    (2, 'out_for_delivery', 2, 'Joseph Mathew', '', '2026-11-24 04:50'),
    (3, 'created', NULL, NULL, '', '2026-11-23 18:05'),
    (3, 'picked_up', NULL, NULL, '', '2026-11-23 20:30'),
    (3, 'at_hub', 3, NULL, '', '2026-11-23 23:10'),
    (4, 'created', NULL, NULL, '', '2026-11-24 05:30'),
    (5, 'created', NULL, NULL, '', '2026-11-21 07:00'),
    (5, 'picked_up', NULL, NULL, '', '2026-11-21 11:20'),
    (5, 'at_hub', 4, NULL, '', '2026-11-22 08:00'),
    (5, 'out_for_delivery', 4, 'Suresh Nair', '', '2026-11-23 05:00'),
    (5, 'failed', NULL, NULL, 'No one home', '2026-11-23 11:25'),
    (6, 'created', NULL, NULL, '', '2026-11-17 09:45'),
    (6, 'picked_up', NULL, NULL, '', '2026-11-17 12:00'),
    (6, 'out_for_delivery', NULL, 'Imran Shaikh', '', '2026-11-18 05:30'),
    (6, 'failed', NULL, NULL, 'Wrong address', '2026-11-18 10:10'),
    (6, 'returned', 2, NULL, '', '2026-11-19 07:40');
