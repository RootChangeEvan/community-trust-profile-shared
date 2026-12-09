-- Community Trust Profile: align the stored background answers with the current app (rev10.2 and later).
-- Paste into the SQL Editor of the community-trust-profile project and click Run.
-- Demo data only (Carmel). Runs as one transaction: if anything fails, nothing changes.
--
-- What it does:
--   1. Saves every story's current background answers to a backup table (so this can be undone).
--   2. Adds "connection to community" (embeddedness) for the 30 Carmel storytellers. Until now these
--      values lived only as placeholders inside index.html. They are demo values read from each
--      invented story, so the rows stay marked background_source = 'inferred'.
--   3. Moves old answer codes to the current options:
--        education  ba_plus     -> college_degree, or graduate_degree for r2, r8, r12, r21, r24
--        education  hs_or_less  -> hs_diploma
--        work       not_paid    -> not_stated
--        language   vietnamese  -> Vietnamese
--        gender     another     -> Another identity
--   Story text, scores and everything else are untouched. Wave 2 stays in the database (the app hides it).

begin;

-- 1. Backup
create table public.ctp_profiles_background_backup_20261209 as
  select id, profile_key, wave_id, background, background_source, now() as saved_at
  from public.ctp_profiles;
alter table public.ctp_profiles_background_backup_20261209 enable row level security;  -- not readable through the public API

-- 2 and 3. Update
with emb(profile_key, val) as (values
  ('r1','deeply_embedded'),('r2','connected'),('r3','connected'),('r4','deeply_embedded'),('r5','few_ties'),('r6','connected'),
  ('r7','deeply_embedded'),('r8','connected'),('r9','connected'),('r10','connected'),('r11','few_ties'),('r12','deeply_embedded'),
  ('r13','few_ties'),('r14','few_ties'),('r15','deeply_embedded'),('r16','isolated'),('r17','deeply_embedded'),('r18','few_ties'),
  ('r19','connected'),('r20','connected'),('r21','deeply_embedded'),('r22','isolated'),('r23','few_ties'),('r24','connected'),
  ('r25','deeply_embedded'),('r26','connected'),('r27','deeply_embedded'),('r28','few_ties'),('r29','few_ties'),('r30','deeply_embedded')
),
carmel as (select id from public.ctp_communities where name = 'Carmel' and is_demo)
update public.ctp_profiles p
set background = p.background
  || case when p.background ? 'embeddedness' then '{}'::jsonb
          else jsonb_build_object('embeddedness', coalesce((select e.val from emb e where e.profile_key = p.profile_key), 'not_stated')) end
  || case p.background->>'education'
       when 'ba_plus' then jsonb_build_object('education', case when p.profile_key in ('r2','r8','r12','r21','r24') then 'graduate_degree' else 'college_degree' end)
       when 'hs_or_less' then '{"education":"hs_diploma"}'::jsonb
       else '{}'::jsonb end
  || case when p.background->>'work' = 'not_paid' then '{"work":"not_stated"}'::jsonb else '{}'::jsonb end
  || case when p.background->>'language' = 'vietnamese' then '{"language":"Vietnamese"}'::jsonb else '{}'::jsonb end
  || case when p.background->>'gender' = 'another' then '{"gender":"Another identity"}'::jsonb else '{}'::jsonb end
where p.community_id in (select id from carmel);

commit;

-- Check. Every row should say true.
select 'stories updated' as check_item, count(*) = 46 as ok from public.ctp_profiles where background ? 'embeddedness'
union all select 'no old codes left', count(*) = 0 from public.ctp_profiles
  where background->>'education' in ('ba_plus','hs_or_less') or background->>'work' = 'not_paid' or background->>'language' = 'vietnamese'
union all select 'backup saved (46 rows)', count(*) = 46 from public.ctp_profiles_background_backup_20261209
union all select 'matches expected values', md5(string_agg(id::text || ':' || background::text, '|' order by id)) = '008f02726399b0bbb924f472ab4dd6d4' from public.ctp_profiles;

-- To undo later (run on its own):
--   update public.ctp_profiles p set background = b.background
--   from public.ctp_profiles_background_backup_20261209 b where b.id = p.id;
