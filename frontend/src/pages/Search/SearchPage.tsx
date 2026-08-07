import React, { useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { Search } from 'lucide-react';
import { useSearchStore } from '../../store/useSearchStore';
import { Input } from '../../components/ui/Input';
import { SearchResults } from '../../components/search/SearchResults';

export const SearchPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const { query, setQuery, results, executeSearch } = useSearchStore();

  const urlQuery = searchParams.get('q') || '';

  useEffect(() => {
    if (urlQuery && urlQuery !== query) {
      setQuery(urlQuery);
      executeSearch(urlQuery);
    }
  }, [urlQuery, query, setQuery, executeSearch]);

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const val = e.target.value;
    setQuery(val);
    if (val) {
      setSearchParams({ q: val });
    } else {
      setSearchParams({});
    }
  };

  return (
    <div className="space-y-8 text-left">
      {/* Header & Main Search Box */}
      <div className="space-y-4 border-b border-slate-800 pb-6">
        <div>
          <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
            <Search className="w-8 h-8 text-rose-500" />
            <span>Universal Search Engine</span>
          </h1>
          <p className="text-xs text-slate-400 mt-1">Cross-entity search across Movies, Users, Actors, Directors, and Communities</p>
        </div>

        <div className="max-w-2xl">
          <Input
            value={query}
            onChange={handleInputChange}
            placeholder="Search by title, handle, actor name, director, or genre..."
            leftIcon={<Search className="w-5 h-5 text-slate-400" />}
            className="py-3 text-base rounded-2xl"
          />
        </div>
      </div>

      <SearchResults results={results} query={query} />
    </div>
  );
};
