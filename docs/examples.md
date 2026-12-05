# Example businesses

The `examples/` folder has sample answers for several kinds of business.
Use them to test the tool, or to see what a report looks like.
Run one with `--answers`:

```bash
aiaudit --answers examples/dental_clinic.json
```

Each file has these parts:

- `business_name`: the name that the report shows.
- `answers`: the yes/no and scale answers for each question.
- `industry` (optional): the industry filter, for example `restaurant`.
- `area_weights` (optional): the weight for each area.

## The examples

- `examples/accounting_firm.json`: a tax and bookkeeping firm with 6 staff.
  Industry: services. Weight: finance.
- `examples/dental_clinic.json`: a dental clinic with 2 dentists and 9 staff.
  Industry: services. Weights: admin and customer support.
- `examples/law_firm.json`: a law firm with 3 lawyers and 4 staff.
  Industry: services. Weights: admin and sales.
- `examples/manufacturer.json`: a metal parts maker with 40 staff.
  Industry: manufacturing. Weight: operations.
- `examples/online_shop.json`: an online shop that imports from China and
  sells in the EU. It has no industry and no area weights.
- `examples/veterinary_clinic.json`: a vet clinic with 3 vets and 8 staff.
  Industry: services. Weights: customer support and HR.
- `examples/restaurant.json`: a restaurant with lunch and dinner service
  at 2 locations. Industry: restaurant. Weights: customer support and HR.
- `examples/real_estate_agency.json`: a real estate agency with 4 agents
  and 3 staff. Industry: services. Weights: sales and admin.
- `examples/travel_agency.json`: a travel agency with 4 agents
  and 5 staff. Industry: services. Weights: sales and customer support.
- `examples/hotel.json`: a hotel with 40 rooms and 12 staff.
  Industry: services. Weights: customer support and HR.
- `examples/beauty_salon.json`: a beauty salon with 3 stylists and 6 staff.
  Industry: services. Weights: marketing and customer support.
- `examples/bakery.json`: a bakery with 2 shops and 9 staff.
  Industry: retail. Weights: marketing and admin.
- `examples/construction_firm.json`: a construction firm with 5 site crews
  and 14 staff. Industry: services. Weights: admin and finance.
- `examples/optician.json`: an optician with 2 shops and 8 staff.
  Industry: retail. Weights: admin and customer support.
- `examples/pharmacy.json`: a pharmacy with 1 shop and 6 staff.
  Industry: retail. Weights: customer support and admin.
- `examples/gym.json`: a gym with 1 site and 10 staff.
  Industry: services. Weights: HR and customer support.
- `examples/it_services_firm.json`: an IT services firm with 1 office and
  12 staff. Industry: services. Weights: admin and finance.
- `examples/car_repair_garage.json`: a car repair garage with 1 site and
  7 staff. Industry: services. Weights: customer support and finance.
- `examples/tutoring_centre.json`: a tutoring centre with 2 sites and
  8 staff. Industry: services. Weights: marketing and admin.
- `examples/bookshop.json`: a bookshop with 1 shop, 4 staff and an online
  shop. Industry: retail. Weights: sales and e-commerce.
- `examples/cleaning_company.json`: a cleaning company with 1 office and
  14 staff. Industry: services. Weights: customer support and finance.

## Make your own example

Copy one of the files and change the answers. Keep the same question keys.
Run `aiaudit --list-questions` to see the keys. Run `aiaudit --list-industries`
to see the industry names. Run `aiaudit --list-areas` to see the area names.
